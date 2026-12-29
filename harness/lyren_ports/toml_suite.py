"""The DOM parse tier of benches/toml: the Lyren port next to Rust toml and Go.

The Blood driver does not load: the commit of pkg/toml that it names is not in
anomalyco/blood any more, and later ones have other names for its types."""

import hashlib
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import tarfile

# The Rust arm of the chart is the borrowed one, the fastest of the drivers of toml 1.2.3.
CRATES = {"rust": "rtoml12-detable", "rust-owned": "rtoml12"}


def corpus(suite, clbg):
    """The files of run.sh: real ones at the commits that it names, and generated ones.
    Every file that a parse reads has to have the digest of corpus.sha256."""
    data = suite.work / "toml-data" / "data"
    (data / "locks").mkdir(parents=True)
    (data / "manifests").mkdir()
    script = (suite.folder / "run.sh").read_text()
    lines = re.findall(r'^fetch "(.+?)"\s+"(.+?)"\s+"(.+?)"\s+"(.+?)"$', script,
                       re.MULTILINE)
    # corpora.nix has fetched them; the digests are checked here as well.
    for *_, target in lines:
        shutil.copyfile(suite.opts.toml_files / target, data / target)
    clbg.command([sys.executable, "-I", suite.folder / "gen_corpus.py", data])
    digests = dict(reversed(line.split()) for line in
                   (suite.folder / "corpus.sha256").read_text().splitlines()
                   if line.strip() and not line.startswith("#"))
    checked = [data / target for *_, target in lines] + [data / "rich-config.toml"]
    for path in checked:
        name = path.relative_to(data).as_posix()
        if clbg.digest(path.read_bytes()) != digests[name]:
            raise ValueError(f"{name} differs from corpus.sha256")
    for kind, pattern in (("locks", "*.Cargo.lock"), ("manifests", "*.Cargo.toml")):
        files = sorted(data.glob(f"{kind}/{pattern}"))
        (data / f"{kind}.list").write_text("".join(f"{path}\n" for path in files))
    return data, {path.name: digests[path.relative_to(data).as_posix()]
                  for path in checked}


def conformance(suite, exe):
    """toml-test: the port accepts every valid case of TOML 1.0 and refuses every invalid
    one, as pkg/toml and toml 0.8 do. toml 1.2 and Go take some of TOML 1.1."""
    folder = suite.work / "toml-test"
    with tarfile.open(suite.opts.toml_test) as archive:
        archive.extractall(folder, filter="data")
    tests = next(folder.iterdir()) / "tests"
    counts = {"valid": 0, "invalid": 0}
    for name in (tests / "files-toml-1.0.0").read_text().split():
        if not name.endswith(".toml"):
            continue
        kind = name.split("/")[0]
        counts[kind] += 1
        run = subprocess.run([exe, "parse", tests / name], capture_output=True,
                             timeout=60)
        if run.returncode != (0 if kind == "valid" else 1):
            raise ValueError(f"toml-test {name}: status {run.returncode}")
    expected = suite.manifest["conformance"]
    for kind, count in counts.items():
        if count != expected[f"toml_test_{kind}_total"]:
            raise ValueError(f"toml-test has {count} {kind} cases")
    return f"toml-test: {counts['valid']} valid and {counts['invalid']} invalid"


def large_tables(suite, built, agree):
    """The port looks through a small table and hashes the keys of a large one, and no
    case of toml-test has a large one. Every program reads tables around that size alike,
    and the port refuses a key that any of them has twice."""
    folder = suite.work / "toml-large"
    folder.mkdir()
    ports = {name: exe for name, (exe, _) in built.items() if name.startswith("lyren")}
    made = []
    for size in (1, 15, 16, 17, 18, 40, 1000):
        keys = "".join(f"k{i} = {i}\n" for i in range(size))
        tables = "".join(f"[root.t{i}]\nn = {i}\n" for i in range(size))
        path = folder / f"large-{size}.toml"
        path.write_text(f"[wide]\n{keys}d.a = 1\nd.b = 2\n{tables}[[root.l]]\n{keys}")
        agree(built, ["parse", path])
        made.append(path.name)
        for twice in (0, size // 2, size - 1):
            for again in (f"k{twice} = 0\n", f"[wide.k{twice}]\n", f"k{twice}.x = 0\n"):
                path = folder / "twice.toml"
                path.write_text(f"[wide]\n{keys}{again}")
                for label, exe in ports.items():
                    run = subprocess.run([exe, "parse", path], capture_output=True, timeout=60)
                    if run.returncode != 1:
                        raise ValueError(f"{label}: duplicate {again!r} after {size} keys "
                                         f"gave status {run.returncode}, expected 1")
    return made


def writable(source, copy):
    """A copy that may be written into: the folders of the Nix store are read-only, and
    so are copies that keep their modes."""
    shutil.copytree(source, copy, copy_function=shutil.copyfile)
    for folder, _, _ in os.walk(copy):
        os.chmod(folder, 0o755)


def rust(suite, clbg, built, native):
    copy = suite.work / "rust-toml"
    writable(suite.folder / "rust", copy)
    flags = native(["-C", "target-cpu=x86-64-v3"])
    home = suite.work / "cargo"
    home.mkdir()
    (home / "config.toml").write_text(
        '[source.crates-io]\nreplace-with = "vendored"\n'
        f'[source.vendored]\ndirectory = "{suite.opts.toml_crates}"\n')
    env = dict(os.environ, RUSTFLAGS=" ".join(flags), CARGO_HOME=str(home),
               RUSTC_WRAPPER="")
    packages = [word for name in CRATES.values() for word in ("-p", name)]
    clbg.command(["cargo", "build", "--release", "--locked", "--offline", *packages], cwd=copy, env=env)
    for label, name in CRATES.items():
        exe = suite.out("tomlbench", label)
        shutil.copy(copy / "target" / "release" / name, exe)
        built[label] = (exe, flags)
    suite.uses(suite.folder / "rust" / "common" / "src" / "lib.rs",
               suite.folder / "rust" / "Cargo.lock")


def go(suite, clbg):
    exe = suite.out("tomlbench", "go")
    copy = suite.work / "go-toml"
    writable(suite.folder / "go", copy)
    writable(suite.opts.toml_modules, copy / "vendor")
    env = dict(os.environ, GOTOOLCHAIN="local", GOTELEMETRY="off", GOPROXY="off",
               GOCACHE=str(suite.work / "go-cache"), GOPATH=str(suite.work / "go-path"),
               GOFLAGS="-mod=vendor")
    level = []
    if platform.machine() == "x86_64":
        env["GOAMD64"] = "v3"
        level = ["GOAMD64=v3"]
    clbg.command(["go", "build", "-o", exe, "."], cwd=copy, env=env)
    suite.uses(suite.folder / "go" / "main.go", suite.folder / "go" / "go.sum")
    return exe, level + ["build"]


def published(suite, clbg, output, expected, name):
    """The stdout of a workload has the BLAKE3 digest that bench.toml names."""
    path = suite.work / "toml-stdout"
    path.write_bytes(output)
    found = clbg.command(["b3sum", "--no-names", path]).decode().strip()
    if found != expected:
        raise ValueError(f"{name}: another output than the published one")


def toml(suite, clbg, agree, native):
    data, digests = corpus(suite, clbg)
    built = suite.lyren("tomlbench", suite.folder / "lyren" / "main.lyr")
    checked = [conformance(suite, exe) for exe, _ in built.values()][:1]
    rust(suite, clbg, built, native)
    built["go"] = go(suite, clbg)
    checked += large_tables(suite, built, agree)
    for workload in suite.manifest["workload"]:
        if workload["tier"] != "dom-parse":
            continue
        args = [data.parent / word if word.startswith("data/") else word
                for word in workload["args"]]
        expected = agree(built, args)
        published(suite, clbg, expected, workload["expected_blake3"], workload["name"])
        case = suite.case(workload["name"], built, args, expected, checked)
        source = Path(workload["file"]).name
        if source in digests:
            case["source_sha256"][source] = digests[source]
        else:
            case["source_sha256"]["corpus.sha256"] = hashlib.sha256(
                (suite.folder / "corpus.sha256").read_bytes()).hexdigest()
        yield case
