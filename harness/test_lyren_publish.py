"""Exercise the publication transaction against a disposable bare repository."""

from contextlib import ExitStack, contextmanager
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from compare_runners import compare
from lyren_pins import defaults, select, validate
from lyren_ports import latest_blood
from lyren_results import generate


ROOT = Path(__file__).resolve().parent.parent


@contextmanager
def changed(path, replacement):
    content = path.read_bytes()
    try:
        if replacement is None:
            path.unlink()
        else:
            path.write_text(replacement)
        yield
    finally:
        path.write_bytes(content)


def check_release():
    current = defaults(ROOT)
    blood = current["blood"]
    rev = blood["source"]["rev"]
    release = dict(draft=False, prerelease=False, tag_name="v" + blood["version"],
                   target_commitish="d" * 40, assets=[
                       dict(name=f"blood-{blood['version']}-{platform}.tar.gz",
                            digest=f"sha256:{digest}")
                       for platform, digest in blood["sha256"].items()])
    tag = f"refs/tags/v{blood['version']}"
    with patch.object(latest_blood.subprocess, "run") as fetch:
        fetch.return_value.stdout = f"{rev}\t{tag}\n"
        assert latest_blood.pin(release, blood) == blood
        assert fetch.call_count == 1 and fetch.call_args.args[0][0] == "git"
        annotated = f"{'b' * 40}\t{tag}\n{rev}\t{tag}^{{}}\n"
        digest = json.dumps({"hash": blood["source"]["hash"]})
        fetch.side_effect = [subprocess.CompletedProcess([], 0, text) for text in (annotated, digest)]
        assert latest_blood.pin(release, {}) == blood
        assert fetch.call_count == 3 and fetch.call_args.args[0][-1].endswith(f"/{rev}.tar.gz")
        for bad in (dict(assets=[]), dict(tag_name="main"), dict(prerelease=True)):
            try:
                latest_blood.pin({**release, **bad}, {})
            except ValueError:
                continue
            raise AssertionError(bad)
        assert fetch.call_count == 3
    try:
        validate(dict(current, blood=dict(blood, source={})))
    except ValueError:
        return
    raise AssertionError("accepted a missing source pin")


def check_comparison(snapshot, root):
    pins = json.loads((snapshot / "pins.json").read_text())
    for size, linux, mac in (("standard", 32, 12), ("compact", 8, 6)):
        target = root / size / "results"
        shutil.copytree(snapshot / "results", target)
        for path in target.rglob("*.json"):
            data = json.loads(path.read_text())
            cpus, os_name = (linux, "ubuntu-2404") if data["system"] == "Linux" else (mac, "macos-15")
            data.update(runner=f"blacksmith-{cpus}vcpu-{os_name}", logical_cpus=cpus)
            path.write_text(json.dumps(data))
    table = "\n".join(compare(root, pins))
    assert table.count("+0.0%") == len(list((root / "standard/results").rglob("*.json")))
    receipt = root / "compact/results/lyren/linux-x86_64/nbody.json"
    data = json.loads(receipt.read_text())
    with ExitStack() as missing:
        for size in ("standard", "compact"):
            folder = root / size / "results/lyren/linux-x86_64"
            for suffix in ("json", "jsonl"):
                missing.enter_context(changed(folder / f"nbody.{suffix}", None))
        try:
            list(compare(root, pins))
        except ValueError:
            pass
        else:
            raise AssertionError("accepted the same missing kernel on both runners")
    programs = {**data["programs"], "lyren": {**data["programs"]["lyren"], "flags": ["different"]}}
    for change in ({"n": 1}, {"runner": "blacksmith-32vcpu-ubuntu-2404"},
                   {"programs": programs}, {"kernel": "different"},
                   {"stdout_sha256": "0" * 64}):
        with changed(receipt, json.dumps({**data, **change})):
            try:
                list(compare(root, pins))
            except ValueError:
                pass
            else:
                raise AssertionError(f"compared incompatible receipts after {change}")


def exercise(snapshot, folder):
    check_comparison(snapshot, folder / "comparison")
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_NAME="Example", GIT_AUTHOR_EMAIL="example@example.org",
               GIT_COMMITTER_NAME="Example", GIT_COMMITTER_EMAIL="example@example.org")
    env["XDG_CONFIG_HOME"] = str(folder / "config")
    ignore = folder / "config/git/ignore"
    ignore.parent.mkdir(parents=True)
    ignore.write_text("/site\n")
    for key in ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE"):
        env.pop(key, None)
    source = folder / "source"
    source.mkdir()
    (source / "harness").symlink_to(ROOT / "harness", target_is_directory=True)
    report = folder / "report"
    shutil.copytree(snapshot, report)

    def run(*args, ok=True):
        p = subprocess.run(args, cwd=source, env=env, text=True, capture_output=True)
        if (p.returncode == 0) != ok:
            raise AssertionError((args, p.returncode, p.stderr))
        return p.stdout.strip()

    def git(*args):
        return run("git", *args)

    def remote(ref):
        return git("ls-remote", "origin", f"refs/heads/{ref}").split()[0]

    git("init", "-q", "-b", "main")
    git("init", "-q", "--bare", "-b", "main", str(folder / "origin.git"))
    git("remote", "add", "origin", str(folder / "origin.git"))
    git("commit", "--allow-empty", "-qm", "test: start from source")
    git("push", "-q", "origin", "main")
    head = git("rev-parse", "HEAD")
    pins = json.loads((report / "pins.json").read_text())
    original = pins["source"]
    (report / "pins.json").write_text(json.dumps(dict(pins, reproduction=head)))
    copied = generate(report)
    assert original[:9] in copied["README.md"] and f"/tree/{head}" in copied["README.md"]
    assert f'"reproduction":"{head}"' in copied["index.html"]
    missing = dict(pins["measured"]["blood"])
    missing.pop("source", None)
    incomplete = dict(pins, reproduction=original, measured=dict(pins["measured"], blood=missing))
    with changed(report / "pins.json", json.dumps(incomplete)):
        try:
            generate(report)
        except ValueError as error:
            assert "invalid Blood package source" in str(error)
        else:
            raise AssertionError("a link back to the same source cannot identify a migrated run")
    current = defaults(ROOT)
    next_pin = dict(current, lyren="a" * 64)
    published = dict(defaults=current, measured=next_pin)
    assert select(current, published) == next_pin
    explicit = dict(current, lyren="b" * 64)
    assert select(explicit, published) == explicit

    def publish(previous, ok=True):
        return run("bash", "harness/lyren_publish.sh", str(report), previous, ok=ok)

    def build(number):
        pins.update(source=head, run=number)
        (report / "pins.json").write_text(json.dumps(pins))
        for name, contents in generate(report).items():
            (report / name).write_text(contents)

    build(1)
    first = publish("")
    assert first and remote("benchmarks") == first
    assert git("rev-list", "--parents", "-1", first) == first
    assert not publish(first)
    build(3)
    second = publish(first)
    assert second and remote("benchmarks") == second
    assert git("cat-file", "-p", second).splitlines()[1] == f"parent {first}"
    tree = set(git("ls-tree", "-r", "--name-only", second).splitlines())
    files = {path.relative_to(report).as_posix() for path in report.rglob("*") if path.is_file()}
    assert tree == files, (len(tree), len(files), sorted(tree ^ files)[:8])
    build(2)
    assert not publish(second)
    build(4)
    assert not publish(first)
    pair = report / "results/lyren/macos-arm64/nbody.jsonl"
    with changed(pair, None):
        publish(second, ok=False)
    with changed(pair, pair.read_text().replace('"stdout_sha256": "', '"stdout_sha256": "0', 1)):
        publish(second, ok=False)
    receipt = pair.with_suffix(".json")
    for path, metadata in ((receipt, {"source": {"visibility": "  Private (internal)"}}),
                           (receipt, {"directory": str(Path("/", "Users", "example"))}),
                           (pair, {"session": "ses" + "_example"})):
        lines = path.read_text().splitlines() if path == pair else [path.read_text()]
        lines[0] = json.dumps({**json.loads(lines[0]), **metadata})
        with changed(path, "\n".join(lines) + "\n"):
            publish(second, ok=False)
    image = next((pair.parent / "ports").glob("image-*.json"))
    doc = json.loads(image.read_text())
    doc["tools"]["blood_source"] = "f" * 40
    with changed(image, json.dumps(doc)):
        publish(second, ok=False)
    with changed(report / "index.html", "stale"):
        publish(second, ok=False)
    assert remote("benchmarks") == second and remote("main") == head
    assert git("rev-parse", "HEAD") == head
    (source / "README.md").write_text("Updated instructions.\n")
    git("add", "--", "README.md")
    git("commit", "-qm", "test: edit the guide during a measurement")
    git("push", "-q", "origin", "main")
    git("switch", "--detach", "-q", head)
    third = publish(second)
    assert third and remote("benchmarks") == third and remote("main") != head
    assert json.loads(git("show", f"{third}:pins.json"))["source"] == head
    assert not publish(second)


if __name__ == "__main__":
    check_release()
    with TemporaryDirectory() as tmp:
        exercise(Path(sys.argv[1]), Path(tmp))
    print("Checked pin selection, publication, late jobs, missing and stale files, and main.")
