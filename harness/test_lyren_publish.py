"""Exercise the publication transaction against a disposable bare repository."""

from contextlib import contextmanager
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from lyren_pins import defaults, select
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


def exercise(snapshot, folder):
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
    pins["reproduction"] = head
    (report / "pins.json").write_text(json.dumps(pins))
    copied = generate(report)
    assert original[:9] in copied["README.md"] and f"/tree/{head}" in copied["README.md"]
    assert f'"reproduction":"{head}"' in copied["index.html"]
    del pins["reproduction"]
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
    with TemporaryDirectory() as tmp:
        exercise(Path(sys.argv[1]), Path(tmp))
    print("Checked pin selection, publication, late jobs, missing and stale files, and main.")
