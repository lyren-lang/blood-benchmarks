"""Build the other Lyren ports next to their reference programs and compare whole processes.

The checks, the timing and the receipt fields are those of the CLBG runner, which this
imports. Every program has to give the published values of its suite before anything is
timed. rustc, go and clang are those on PATH.
"""

import argparse
import importlib.util
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from datetime import datetime, timezone


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
BENCHES = ROOT / "benches"
SUITES = ("compile-time", "smhasher3-hash", "csv", "bvr41")
# The sizes below the reference size at which both programs of a kernel have to agree. A
# kernel that the port gets later is checked against sums.tsv alone until it is listed
# here, since its size may not mean the same in both.
BVR_SIZED = ("vec_sum_i64", "vec_index_write", "vec_push_pop", "bitset_and",
             "str_split_lines", "heapsort", "hashmap", "map_u64_lookup")
BVR_SIZES = [1, 7, 1000, 65537]


def load_clbg():
    sys.dont_write_bytecode = True
    path = BENCHES / "clbg-kernels" / "lyren" / "run.py"
    spec = importlib.util.spec_from_file_location("clbg", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


clbg = load_clbg()


def toml(path):
    return tomllib.loads(path.read_text())


def native(flags):
    """The documented flags name the x86 level of the Linux runners; use the CPU of the
    CLBG runner on Apple silicon instead."""
    if not clbg.DARWIN:
        return list(flags)
    return [clbg.TARGET if f == "-march=x86-64-v3"
            else f.replace("target-cpu=x86-64-v3", f"target-cpu={clbg.CPU}") for f in flags]


class Suite:
    """Builds programs from the sources of one suite, keeping the flags of each."""

    def __init__(self, name, opts, work):
        self.name, self.opts, self.work = name, opts, work
        self.folder = BENCHES / name
        self.manifest = toml(self.folder / "bench.toml")
        self.scope = self.manifest["benchmark"]["tier"]
        self.sources = {}

    def out(self, program, label):
        return self.work / f"{self.name}-{program}-{label}"

    def uses(self, *paths):
        for path in paths:
            self.sources[str(path.relative_to(ROOT))] = clbg.digest(path.read_bytes())

    def lyren(self, program, source, extra=()):
        built = {}
        drivers = {"lyren": self.opts.lyr}
        if self.opts.compare_lyr:
            drivers["lyren-candidate"] = self.opts.compare_lyr
        for label, driver in drivers.items():
            exe = self.out(program, label)
            clbg.command([driver, "check", "--dialect", "full", source], cwd=self.work)
            clbg.command([driver, "build", "--dialect", "full", *extra, source,
                          "--out", exe], cwd=self.work)
            built[label] = (exe, ["build", "--dialect", "full", *extra])
        self.uses(*sorted(source.parent.glob("*.lyr")))
        return built

    def c(self, program, source, flags):
        exe = self.out(program, "c")
        # The source first: a linker may drop a library that is named before its user.
        clbg.command(["clang", source, *flags, "-o", exe])
        self.uses(source)
        return exe, flags

    def rust(self, program, source, flags, label="rust", extra=()):
        exe = self.out(program, label)
        clbg.command(["rustc", *flags, *extra, source, "-o", exe])
        self.uses(source)
        return exe, flags

    def go(self, program, folder):
        exe = self.out(program, "go")
        copy = self.work / f"go-{program}"
        shutil.copytree(folder, copy)
        env = dict(os.environ, GOTOOLCHAIN="local", GOTELEMETRY="off",
                   GOCACHE=str(self.work / "go-cache"), GOPATH=str(self.work / "go-path"))
        rival = self.manifest["rivals"]["go"]
        if platform.machine() == "x86_64":
            env.update(rival["release_env"])
        clbg.command(["go", *rival["release_flags"], "-o", exe, "."], cwd=copy, env=env)
        self.uses(folder / "main.go", folder / "go.mod")
        level = [f"GOAMD64={env['GOAMD64']}"] if "GOAMD64" in env else []
        return exe, level + rival["release_flags"]

    def case(self, program, built, args, expected, controls=(), canon=None):
        return dict(suite=self.name, program=program, scope=self.scope, built=built,
                    args=args, expected=expected, controls=list(controls), canon=canon,
                    source_sha256=dict(self.sources))


def rejects(built, args):
    """Status 2 and no output. The wording of a message is no published value, and the
    port of the hash has none for a malformed number."""
    for exe, _ in built.values():
        run = subprocess.run([exe, *map(str, args)], stdin=subprocess.DEVNULL,
                             capture_output=True, timeout=60)
        if run.returncode != 2 or run.stdout:
            raise ValueError(f"{exe.name} did not reject {args} with status 2")


def agree(built, args, expected=None, canon=None):
    """Every program gives the same output, which is expected if that is published."""
    for exe, _ in built.values():
        _, data = clbg.checked(exe, args, expected, canon=canon)
        expected = data
    return expected


def compile_time(suite):
    golden = {w["name"]: w["golden_stdout"] for w in suite.manifest["workload"]}
    c_flags = native(suite.manifest["rivals"]["clang"]["release_flags"])
    rust_flags = native(suite.manifest["rivals"]["rustc"]["release_flags"])
    langs = suite.folder / "langs"
    for program in ("heapsort", "sieve"):
        suite.sources = {}
        built = suite.lyren(program, suite.folder / "lyren" / f"{program}.lyr")
        built["c"] = suite.c(program, langs / "c" / f"{program}.c", c_flags)
        built["rust"] = suite.rust(program, langs / "rust" / program / "src" / "main.rs",
                                   rust_flags)
        built["go"] = suite.go(program, langs / "go" / program)
        expected = agree(built, [], f"{golden[program]}\n".encode())
        yield suite.case(program, built, [], expected)


def smhasher(suite):
    folder = suite.folder
    flags = native(suite.manifest["environment"]["c_flags"].split())
    built = suite.lyren("rapidhash", folder / "lyren" / "main.lyr", ["--memory", "512"])
    built["c"] = suite.c("rapidhash", folder / "c" / "main.c", flags)
    suite.uses(folder / "c" / "rapidhash.h")
    published = suite.manifest["verify"]["expected_stdout_sha256"]
    for label, (exe, _) in built.items():
        _, data = clbg.checked(exe, suite.manifest["verify"]["args"])
        if clbg.digest(data) != published:
            raise ValueError(f"{label} verify differs from the published SHA-256")
    for args in ([], ["bench", "16"], ["bench", "2x", "1"], ["bench", "16", "-1"]):
        rejects(built, args)
    controls = [["bench", n, 1000] for n in (0, 1, 7, 16, 17, 112, 113, 4097)]
    for args in controls:
        agree(built, args)
    for workload in suite.manifest["workload"]:
        expected = agree(built, workload["args"])
        yield suite.case(workload["name"], built, workload["args"], expected,
                         [" ".join(map(str, args)) for args in controls])


def csv_result(stdout):
    """The values of a RESULT line without its times."""
    words = stdout.decode().split()
    values = dict(word.split("=", 1) for word in words[1:])
    keys = ("bytes", "rows", "fields", "unesc", "hash")
    if words[:1] != ["RESULT"] or not set(keys) <= values.keys():
        raise ValueError(f"not a RESULT line: {stdout[:200]!r}")
    return (" ".join(f"{key}={values[key]}" for key in keys) + "\n").encode()


def csv(suite):
    folder = suite.folder
    release = toml(folder / "Cargo.toml")["profile"]["release"]
    edition = toml(folder / "crates" / "Cargo.toml")["package"]["edition"]
    default = re.search(r"^BENCH_RUSTFLAGS=\$\{RUSTFLAGS:-(.+)\}$",
                        (folder / "run.sh").read_text(), re.MULTILINE)[1]
    flags = native([f"--edition={edition}", "-C", f"opt-level={release['opt-level']}",
                    *default.split()])
    # Cargo would fetch the crates of the other parsers; these two files need none.
    library = suite.work / "libcsv_common.rlib"
    common = folder / "common" / "src" / "lib.rs"
    clbg.command(["rustc", *flags, "--crate-type", "rlib", "--crate-name", "csv_common",
                  common, "-o", library])
    generator, _ = suite.rust("gen_data", folder / "crates" / "src" / "bin" / "gen_data.rs",
                              flags)
    data = suite.work / "csv-data"
    data.mkdir()
    clbg.command([generator, data])
    suite.sources = {}
    built = suite.lyren("csv", folder / "lyren" / "main.lyr")
    built["rust"] = suite.rust(
        "csv", folder / "crates" / "src" / "bin" / "rust_naive.rs",
        flags + ["-C", f"lto={release['lto']}"], extra=["--extern", f"csv_common={library}"])
    suite.uses(common)

    sums, limits = {}, {"oversize_field": (1024, 65536), "oversize_quoted": (1024, 65536),
                        "too_many_fields": (16777216, 16)}
    for line in (folder / "sums.tsv").read_text().splitlines():
        cells = line.split("\t")
        if cells[0] in ("WORKLOAD", "FIXTURE"):
            values = zip(("bytes", "rows", "fields", "unesc", "hash"), cells[3:])
            sums[cells[1], cells[2]] = (" ".join(f"{k}={v}" for k, v in values) + "\n").encode()
    for (name, mode), expected in sums.items():
        agree(built, [data / f"{name}.csv", mode, 0, 1], expected, csv_result)
    for name, (field, fields) in limits.items():
        rejects(built, [data / f"{name}.csv", "parse", 0, 1, field, fields])
    rejects(built, [data / "edge_cases.csv", "other", 0, 1])
    controls = [f"{name} {mode}" for name, mode in sums] + list(limits)
    for name, mode in sums:
        if mode == "parse" and name != "edge_cases":
            yield suite.case(name, built, [data / f"{name}.csv", mode, 0, 1],
                             sums[name, mode], controls, csv_result)


def bvr41(suite):
    folder = suite.folder
    entry = folder / "lyren" / "main.lyr"
    names = re.findall(r'text\.equal name "([a-z0-9_]+)"', entry.read_text())
    if not names:
        raise ValueError("found no kernel in the Lyren port of bvr41")
    sums = dict(line.split("\t") for line in (folder / "sums.tsv").read_text().splitlines()
                if line and not line.startswith("#"))
    script = (folder / "run.sh").read_text()
    target = re.search(r"^TARGET_CPU=\$\{TARGET_CPU:-(.+)\}$", script, re.MULTILINE)[1]
    flags = native(["--edition", "2024", "-C", "opt-level=3", "-C", f"target-cpu={target}"])
    built = suite.lyren("bvr", entry)
    built["rust"] = suite.rust("bvr", HERE / "bvr_std_one.rs", flags)
    suite.uses(folder / "std" / "src" / "main.rs")
    rejects(built, ["no_such_kernel"])
    for name in names:
        if name == "zstd_decompress":
            print("  zstd_decompress: the Rust standard library has no decoder, not measured")
            continue
        expected = agree(built, [name], f"{sums[name]}\n".encode())
        controls = BVR_SIZES if name in BVR_SIZED else []
        for size in controls:
            agree(built, [name, size])
        yield suite.case(name, built, [name], expected, controls)


def versions(opts, names):
    found = clbg.host_tools(opts)
    found["rustc"] = clbg.command(["rustc", "--version"]).decode().strip()
    if "compile-time" in names:
        found["go"] = clbg.command(["go", "env", "GOVERSION"]).decode().strip()
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("verify", "bench"))
    parser.add_argument("--lyr", required=True, type=Path, help="Lyren driver")
    parser.add_argument("--compare-lyr", type=Path, help="additional local Lyren driver")
    parser.add_argument("--compare-revision", help="revision or patch label for that driver")
    parser.add_argument("--runs", type=clbg.positive, default=10)
    parser.add_argument("--warmup", type=clbg.positive, default=3)
    parser.add_argument("--output", type=Path, help="new directory for raw results")
    parser.add_argument("suites", nargs="*", metavar="SUITE", help=", ".join(SUITES))
    opts = parser.parse_intermixed_args()
    if bool(opts.compare_lyr) != bool(opts.compare_revision):
        parser.error("supply --compare-lyr and --compare-revision together")
    opts.lyr = opts.lyr.resolve(strict=True)
    if opts.compare_lyr:
        opts.compare_lyr = opts.compare_lyr.resolve(strict=True)
    names = opts.suites or list(SUITES)
    if set(names) - set(SUITES) or len(set(names)) != len(names):
        parser.error("choose distinct suites from " + ", ".join(SUITES))
    path, revision = os.environ["PATH"], os.environ["LYREN_REVISION"]
    folder = clbg.evidence_folder(opts.output, "lyren-ports-")
    print(f"Local evidence: {folder}", flush=True)
    run_suite = {"compile-time": compile_time, "smhasher3-hash": smhasher,
                 "csv": csv, "bvr41": bvr41}
    # The inputs of csv are large and generated, so they stay outside of the repository.
    with tempfile.TemporaryDirectory(prefix="lyren-ports-") as root:
        work = Path(root).resolve()
        os.environ.clear()
        os.environ.update(LYREN_REVISION=revision, PATH=path, HOME=str(work),
                          TMPDIR=str(work), LC_ALL="C")
        context = dict(
            system=platform.system(), machine=platform.machine(), release=platform.release(),
            tools=versions(opts, names), mode=opts.mode, locked=False, publishable=False,
            driver_sha256=clbg.digest(Path(__file__).read_bytes()),
            clbg_driver_sha256=clbg.digest(Path(clbg.__file__).read_bytes()),
        )
        print(json.dumps(context["tools"]), flush=True)
        if opts.mode == "bench":
            print("Directional only. Unlocked whole processes, alternating order, no wins.")
        for name in names:
            suite = Suite(name, opts, work)
            manifest = clbg.digest((suite.folder / "bench.toml").read_bytes())
            for case in run_suite[name](suite):
                receipt = f"{name}-{case['program']}"
                expected, built = case["expected"], case.pop("built")
                canon, args = case.pop("canon"), case["args"]
                del case["expected"]
                print(f"PASS {receipt} {len(expected)} bytes {clbg.digest(expected)}",
                      flush=True)
                # Only the names of input files: their folder is the temporary one.
                case["args"] = [a.name if isinstance(a, Path) else a for a in args]
                details = dict(
                    context, **case, manifest_sha256=manifest,
                    stdout_sha256=clbg.digest(expected), stdout_bytes=len(expected),
                    programs={label: clbg.describe(exe, label, flags)
                              for label, (exe, flags) in built.items()},
                )
                if opts.mode == "bench":
                    details.update(started=datetime.now(timezone.utc).isoformat(),
                                   runs=opts.runs, warmup=opts.warmup,
                                   timer="perf_counter_ns",
                                   order="alternating forward/reverse")
                    programs = {label: exe for label, (exe, _) in built.items()}
                    with (folder / f"{receipt}.jsonl").open("x") as log:
                        details["summary"] = clbg.measure(
                            programs, args, expected, opts, log, canon)
                (folder / f"{receipt}.json").write_text(
                    json.dumps(details, indent=2) + "\n")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        print(error, file=sys.stderr)
        sys.stderr.buffer.write(error.stdout + error.stderr)
        sys.exit(1)
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        sys.exit(str(error))
