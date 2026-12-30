"""Build the other Lyren ports next to their reference programs and compare whole processes.

The checks, the timing and the receipt fields are those of the CLBG runner, which this
imports. Every program has to give the published values of its suite before anything is
timed. rustc, go, clang and clang++ are those on PATH.
"""

import argparse
import importlib.util
from itertools import product
import json
from math import isqrt
import os
from pathlib import Path
import platform
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import tomllib
from datetime import datetime, timezone


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
BENCHES = ROOT / "benches"
SUITES = ("compile-time", "smhasher3-hash", "csv", "bvr41", "float-url", "image", "toml")
# The sizes below the reference size at which both programs of a kernel have to agree. A
# kernel that the port gets later is checked against sums.tsv alone until it is listed
# here, since its size may not mean the same in both.
BVR_SIZED = ("vec_sum_i64", "vec_index_write", "vec_push_pop", "bitset_and",
             "str_split_lines", "heapsort", "hashmap", "map_u64_lookup")
BVR_SIZES = [1, 7, 1000, 65537]


def load(name, path):
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


clbg = load("clbg", BENCHES / "clbg-kernels" / "lyren" / "run.py")
BLOOD = clbg.BLOOD
image_suite = load("image_suite", HERE / "image_suite.py")
toml_suite = load("toml_suite", HERE / "toml_suite.py")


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
        # float-url has its keys at the top of the file.
        self.scope = self.manifest.get("benchmark", self.manifest)["tier"]
        self.sources = {}

    def out(self, program, label):
        return self.work / f"{self.name}-{program}-{label}"

    def uses(self, *paths):
        for path in paths:
            self.sources[str(path.relative_to(ROOT))] = clbg.digest(path.read_bytes())

    def lyren(self, program, source, extra=(), *, modules=None, variant=None,
              baseline_extra=()):
        built = {}
        drivers = clbg.lyren_drivers(self.opts)
        if variant:
            # Previous sources only promise the standard port.
            drivers = {f"{key}-{variant}": driver for key, driver in drivers.items()
                       if key in ("lyren", "lyren-candidate")}
        for label, driver in drivers.items():
            exe = self.out(program, label)

            of = clbg.lyren_source(label, self.opts, source, source.relative_to(ROOT))
            flags = (*extra, *(baseline_extra if label == "lyren-baseline" else ()))

            def build(driver=driver, exe=exe, of=of, flags=flags):
                clbg.command([driver, "check", "--dialect", "full", of], cwd=self.work)
                clbg.command([driver, "build", "--dialect", "full", *flags, of,
                              "--out", exe], cwd=self.work)

            if clbg.build_lyren(label, f"{self.name} {program}", build):
                built[label] = (exe, ["build", "--dialect", "full", *flags])
        if modules is None:
            self.uses(*sorted(source.parent.glob("*.lyr")))
        else:
            self.uses(source, *modules)
        return built

    def c(self, program, source, flags):
        exe = self.out(program, "c")
        # The source first: a linker may drop a library that is named before its user.
        clbg.command(["clang", source, *flags, "-o", exe])
        self.uses(source)
        return exe, flags

    def cpp(self, program, source, flags, include):
        exe = self.out(program, "cpp")
        clbg.command(["clang++", *flags, f"-I{include}", source, "-o", exe])
        self.uses(source)
        return exe, flags

    def blood(self, program, package, entry):
        exe = self.out(program, "blood")
        copy = self.work / f"blood-{self.name}-{program}"
        shutil.copytree(package, copy)
        blood = [self.opts.blood, "--db", f"{copy}.db"]
        clbg.command([*blood, "load", "."], cwd=copy)
        clbg.command([*blood, "build", "--release", entry, "-o", exe], cwd=copy)
        self.uses(*sorted(package.glob("*.blood")))
        return exe, ["build", "--release"]

    def rust(self, program, source, flags, label="rust", extra=()):
        exe = self.out(program, label)
        clbg.command(["rustc", *flags, *extra, source, "-o", exe])
        self.uses(source)
        return exe, flags

    def go(self, program, folder, extra=()):
        exe = self.out(program, "go")
        copy = self.work / f"go-{program}"
        shutil.copytree(folder, copy)
        env = dict(os.environ, GOTOOLCHAIN="local", GOTELEMETRY="off",
                   GOCACHE=str(self.work / "go-cache"), GOPATH=str(self.work / "go-path"))
        rival = self.manifest["rivals"]["go"]
        if platform.machine() == "x86_64":
            env.update(rival["release_env"])
        flags = [*rival["release_flags"], *extra]
        clbg.command(["go", *flags, "-o", exe, "."], cwd=copy, env=env)
        self.uses(folder / "main.go", folder / "go.mod")
        level = [f"GOAMD64={env['GOAMD64']}"] if "GOAMD64" in env else []
        return exe, level + flags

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


def check_heaps(suite):
    """Check the sort independently of the generator and final FNV digest."""
    high = (1 << 64) - 1
    inputs = [xs for n in range(5) for xs in product((0, 1 << 63, high), repeat=n)]
    for n in (7, 8, 9, 31, 32, 33, 127, 128, 129):
        inputs.extend((range(n), range(n - 1, -1, -1), [high, 0] * (n // 2) + [high] * (n % 2)))
    source = suite.folder / "lyren" / "heap_controls.lyr"
    exe = suite.out("heapsort", "controls")
    for driver in (suite.opts.lyr, suite.opts.compare_lyr):
        if driver:
            clbg.command([driver, "build", "--dialect", "full", source, "--out", exe],
                         cwd=suite.work)
            for xs in inputs:
                expected = "".join(f"{x}\n" for x in sorted(xs)).encode()
                clbg.checked(exe, xs, expected)
    return [f"sorted words for {len(inputs)} heaps"]


def check_sieves(suite):
    """Check both entry points against trial division at square and group boundaries."""
    limits = (*range(18), 24, 25, 26, 48, 49, 50, 63, 64, 65, 120, 121, 122, 255, 256,
              257, 1023, 1024, 2047, 2048, 4095, 4096, 4097, 65535, 65537)
    primes = [i for i in range(2, max(limits) + 1)
              if all(i % d for d in range(2, isqrt(i) + 1))]
    folder = suite.folder / "lyren"
    scratch = suite.work / "sieve-controls"
    scratch.mkdir()
    shutil.copyfile(folder / "primes.lyr", scratch / "primes.lyr")
    for name in ("sieve", "sieve_odd"):
        template = (folder / f"{name}.lyr").read_text()
        if template.count("10000001") != 2:
            raise ValueError(f"cannot resize the array and slice in {name}")
        source = scratch / f"{name}.lyr"
        exe = scratch / name
        for n in limits:
            subset = [p for p in primes if p <= n]
            expected = f"{len(subset)} {sum(subset)}\n".encode()
            source.write_text(template.replace("10000001", str(n + 1)))
            for driver in (suite.opts.lyr, suite.opts.compare_lyr):
                if driver:
                    clbg.command([driver, "build", "--dialect", "full", source, "--out", exe],
                                 cwd=scratch)
                    clbg.checked(exe, [], expected)
    return [f"trial division through {n}" for n in limits]


def compile_time(suite):
    golden = {w["name"]: w["golden_stdout"] for w in suite.manifest["workload"]}
    c_flags = native(suite.manifest["rivals"]["clang"]["release_flags"])
    rust_flags = native(suite.manifest["rivals"]["rustc"]["release_flags"])
    langs = suite.folder / "langs"
    controls = check_sieves(suite) if suite.opts.sieve_trial else ()
    names = (("sieve",) if suite.opts.sieve_trial else
             ("heapsort", "sieve", "mandelbrot", "nbody"))
    for program in names:
        suite.sources = {}
        source = suite.folder / "lyren" / f"{program}.lyr"
        # Several independent entry points share this directory.
        modules = (source.with_name("primes.lyr"),) if program == "sieve" else ()
        built = suite.lyren(program, source, modules=modules)
        if suite.opts.sieve_trial:
            built.update(suite.lyren(program, source.with_name("sieve_odd.lyr"),
                                     modules=modules, variant="odd"))
        # mandelbrot prints a digest of every pixel, which a fused multiply-add changes.
        # clang and Go fuse unless they are told not to.
        exact = program == "mandelbrot"
        built["c"] = suite.c(program, langs / "c" / f"{program}.c",
                             c_flags + (["-ffp-contract=off"] if exact else []))
        built["rust"] = suite.rust(program, langs / "rust" / program / "src" / "main.rs",
                                   rust_flags)
        built["go"] = suite.go(program, langs / "go" / program,
                               ["-gcflags=-d=fmahash=n"] if exact else [])
        built[BLOOD] = suite.blood(program, langs / "blood" / program, f"{program}.main")
        expected = agree(built, [], f"{golden[program]}\n".encode())
        checks = check_heaps(suite) if program == "heapsort" else controls
        yield suite.case(program, built, [], expected, checks)


def smhasher(suite):
    folder = suite.folder
    flags = native(suite.manifest["environment"]["c_flags"].split())
    built = suite.lyren("rapidhash", folder / "lyren" / "main.lyr",
                        baseline_extra=["--memory", "512"])
    built["c"] = suite.c("rapidhash", folder / "c" / "main.c", flags)
    suite.uses(folder / "c" / "rapidhash.h")
    built[BLOOD] = suite.blood("rapidhash", folder / "blood", "smhasher3_hash.main")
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
    before = ""
    if "lyren-baseline" in built:
        before = (suite.opts.baseline_sources / entry.relative_to(ROOT)).read_text()
    built["rust"] = suite.rust("bvr", HERE / "bvr_std_one.rs", flags)
    suite.uses(folder / "std" / "src" / "main.rs")
    rejects(built, ["no_such_kernel"])
    for name in names:
        if name == "zstd_decompress":
            print("  zstd_decompress: the Rust standard library has no decoder, not measured")
            continue
        # A kernel that the port of the baseline did not have yet has no baseline.
        has = {label: program for label, program in built.items()
               if label != "lyren-baseline" or f'"{name}"' in before}
        expected = agree(has, [name], f"{sums[name]}\n".encode())
        controls = BVR_SIZES if name in BVR_SIZED else []
        for size in controls:
            agree(has, [name, size])
        yield suite.case(name, has, [name], expected, controls)


def float_url(suite):
    """The float half. The URL half has no Lyren port."""
    folder = suite.folder
    data = next(f for f in suite.manifest["data"]["files"] if f["name"] == "floats")
    parse = next(b for b in suite.manifest["benchmarks"] if b["id"] == "float-parse")
    rival = next(v for v in parse["variants"] if v["name"].endswith("(memchr)"))
    words = shlex.split(rival["build"])[1:]
    flags = native([w for w in words
                    if w.startswith("-") and w != "-o" and not w.startswith("-I")])

    floats = suite.work / "float-data" / "floats.txt"
    load("float_gen", folder / "data" / "gen.py").gen_floats(str(floats))
    content = floats.read_bytes()
    if clbg.digest(content) != data["sha256"]:
        raise ValueError("gen.py made another input than the one of bench.toml")
    include = suite.work / "fast-float"
    (include / "fast_float").mkdir(parents=True)
    shutil.copyfile(suite.opts.fast_float, include / "fast_float" / "fast_float.h")

    suite.sources = {}
    built = suite.lyren("float-parse", folder / "lyren" / "float.lyr")
    built[BLOOD] = suite.blood("float-parse", folder / "float" / "blood",
                               "float_bench.main")
    built["cpp"] = suite.cpp("float-parse", folder / "float" / "cpp" / "main.cpp", flags,
                             include)
    rejects(built, [])
    lines = content.splitlines(keepends=True)
    sizes = (0, 1, 7, 1000)
    for size in sizes:
        head = suite.work / "float-data" / f"head-{size}.txt"
        head.write_bytes(b"".join(lines[:size]))
        agree(built, [head])
    expected = agree(built, [floats], f"{parse['parity_stdout']}\n".encode())
    case = suite.case("float-parse", built, [floats], expected, sizes)
    case["source_sha256"]["fast_float.h"] = clbg.digest(suite.opts.fast_float.read_bytes())
    yield case


def versions(opts, names):
    found = clbg.host_tools(opts)
    found["current"] = clbg.blood_version(opts.blood)
    if "image" in names:
        found["blood_source"] = opts.blood_source_revision
    found["rustc"] = clbg.command(["rustc", "--version"]).decode().strip()
    if {"compile-time", "toml"} & set(names):
        found["go"] = clbg.command(["go", "env", "GOVERSION"]).decode().strip()
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("verify", "bench"))
    parser.add_argument("--lyr", required=True, type=Path, help="Lyren driver")
    parser.add_argument("--blood", required=True, type=Path,
                        help=f"Blood {clbg.BLOOD_PIN} driver")
    parser.add_argument("--fast-float", required=True, type=Path,
                        help="fast_float.h of the release that float-url names")
    parser.add_argument("--image-libs", required=True,
                        help="compiler flags that find libpng, libjpeg and libwebp")
    parser.add_argument("--blood-source-revision", help="commit supplying Blood's image package")
    parser.add_argument("--blood-source", required=True, type=Path,
                        help="checkout of anomalyco/blood with the pkg/ that image takes")
    parser.add_argument("--toml-test", required=True, type=Path,
                        help="the source archive of toml-test that toml names")
    for name, what in (("files", "the files that run.sh of toml fetches"),
                       ("crates", "its crates, vendored"),
                       ("modules", "its Go modules, vendored")):
        parser.add_argument(f"--toml-{name}", required=True, type=Path,
                            help=f"a folder with {what}")
    parser.add_argument("--compare-lyr", type=Path, help="additional local Lyren driver")
    parser.add_argument("--compare-revision", help="revision or patch label for that driver")
    clbg.add_baseline(parser)
    parser.add_argument("--sieve-trial", action="store_true",
                        help="compare the standard and odd-only sieves in compile-time")
    parser.add_argument("--runs", type=clbg.positive, default=10, help="most measured rounds")
    parser.add_argument("--budget", type=clbg.positive, default=15,
                        help="seconds of measured time after which "
                             f"{clbg.MIN_RUNS} rounds are enough")
    parser.add_argument("--warmup", type=clbg.positive, default=1)
    parser.add_argument("--output", type=Path, help="new directory for raw results")
    parser.add_argument("suites", nargs="*", metavar="SUITE", help=", ".join(SUITES))
    opts = parser.parse_intermixed_args()
    if bool(opts.compare_lyr) != bool(opts.compare_revision):
        parser.error("supply --compare-lyr and --compare-revision together")
    opts.lyr = opts.lyr.resolve(strict=True)
    opts.blood = opts.blood.resolve(strict=True)
    opts.fast_float = opts.fast_float.resolve(strict=True)
    opts.blood_source = opts.blood_source.resolve(strict=True)
    opts.toml_test = opts.toml_test.resolve(strict=True)
    opts.toml_files = opts.toml_files.resolve(strict=True)
    opts.toml_crates = opts.toml_crates.resolve(strict=True)
    opts.toml_modules = opts.toml_modules.resolve(strict=True)
    if opts.compare_lyr:
        opts.compare_lyr = opts.compare_lyr.resolve(strict=True)
    clbg.take_baseline(parser, opts)
    names = opts.suites or list(SUITES)
    if opts.sieve_trial and names != ["compile-time"]:
        parser.error("--sieve-trial requires exactly the compile-time suite")
    if "image" in names and not re.fullmatch("[0-9a-f]{40}", opts.blood_source_revision or ""):
        parser.error("supply the image source commit with --blood-source-revision")
    if set(names) - set(SUITES) or len(set(names)) != len(names):
        parser.error("choose distinct suites from " + ", ".join(SUITES))
    path, revision = os.environ["PATH"], os.environ["LYREN_REVISION"]
    runner = clbg.runner_info()
    folder = clbg.evidence_folder(opts.output, "lyren-ports-")
    print(f"Local evidence: {folder}", flush=True)
    run_suite = {"compile-time": compile_time, "smhasher3-hash": smhasher,
                 "csv": csv, "bvr41": bvr41, "float-url": float_url,
                 "image": lambda suite: image_suite.image(suite, clbg, agree, native),
                 "toml": lambda suite: toml_suite.toml(suite, clbg, agree, native)}
    # The inputs of csv are large and generated, so they stay outside of the repository.
    with tempfile.TemporaryDirectory(prefix="lyren-ports-") as root:
        work = Path(root).resolve()
        os.environ.clear()
        os.environ.update(LYREN_REVISION=revision, PATH=path, HOME=str(work),
                          TMPDIR=str(work), LC_ALL="C", BLOOD_CPU=clbg.CPU, BLOOD_JOBS="3")
        context = dict(
            system=platform.system(), machine=platform.machine(), release=platform.release(),
            **runner, tools=versions(opts, names), mode=opts.mode, locked=False, publishable=False,
            blood_cpu=clbg.CPU,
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
                                   max_runs=opts.runs, budget_s=opts.budget,
                                   warmup=opts.warmup, timer="perf_counter_ns",
                                   order="alternating forward/reverse")
                    programs = {label: exe for label, (exe, _) in built.items()}
                    with (folder / f"{receipt}.jsonl").open("x") as log:
                        details["summary"], details["runs"] = clbg.measure(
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
