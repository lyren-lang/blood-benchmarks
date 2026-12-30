"""Build the pinned sources in isolation and compare whole processes on one host."""

import argparse
from functools import cache
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
import tomllib
from datetime import datetime, timezone


HERE = Path(__file__).resolve().parent
SUITE = HERE.parent
# The release of Blood to compare with. lyren.yml keeps this file at the latest one.
BLOOD_PIN = json.loads((HERE / "blood.json").read_text())["version"]
BLOOD = f"blood-{BLOOD_PIN}"
DARWIN = sys.platform == "darwin"
CPU = "apple-m1" if DARWIN else "x86-64-v3"
TARGET = "-mcpu=apple-m1" if DARWIN else "-march=x86-64-v3"
CASES = {
    "fannkuch-redux": [0, 1, 2, 3, 4, 5, 6, 8, 9],
    "nbody": [0, 1, 2, 10, 100, 10000],
    "spectral-norm": [1, 2, 3, 10, 49, 127],
    "mandelbrot": [0, 1, 2, 7, 8, 9, 15, 16, 17, 129],
    "binary-trees": [0, 1, 4, 5, 6, 7, 8, 9, 11],
}
VARIANTS = {
    "strict": CASES,
    "tuned": {
        "fannkuch-redux": list(range(10)),
        "spectral-norm": [*range(1, 12), 49, 127],
        "mandelbrot": [*range(18), 31, 32, 33, 129],
    },
    "simd": {
        "nbody": [*CASES["nbody"], 3, 17, 257, 4097, 65536],
        "spectral-norm": [*range(1, 34), 49, 127, 257],
    },
}
LIMITS = {
    "fannkuch-redux": 20, "nbody": 4294967295, "spectral-norm": 1000000000,
    "mandelbrot": 16000, "binary-trees": 30,
}
# The rounds that every program gets, however long they take.
MIN_RUNS = 3
INVALID = ("", "2x", "-1", "-0", "+", "++1", " 1", "1_0", "18446744073709551616")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def manifest():
    rows = tomllib.loads((SUITE / "bench.toml").read_text())["kernel"]
    return {row["name"]: row for row in rows}


def command(args, **kwargs):
    return subprocess.run(
        args, stdin=subprocess.DEVNULL, capture_output=True, timeout=300,
        check=True, **kwargs
    ).stdout


def lyren_tools(driver):
    where = driver.resolve().parent
    paths = [driver, where / "next_coda", where / "aarch64_macos", where / "x64_linux"]
    return {path.name: digest(path.read_bytes()) for path in paths if path.is_file()}


def host_tools(opts):
    versions = {"python": platform.python_version()}
    versions["clang"] = command(["clang", "--version"]).decode().splitlines()[0]
    versions["lyren"] = os.environ["LYREN_REVISION"]
    versions["lyren_sha256"] = lyren_tools(opts.lyr)
    if opts.compare_lyr:
        versions["candidate"] = opts.compare_revision
        versions["candidate_sha256"] = lyren_tools(opts.compare_lyr)
    if opts.previous_ports:
        versions["previous_ports"] = opts.previous_revision
    if opts.baseline_lyr:
        versions["baseline_ports"] = opts.baseline_ports
        versions["baseline"] = opts.baseline_revision
        versions["baseline_sha256"] = lyren_tools(opts.baseline_lyr)
    if DARWIN:
        versions["macos"] = command(["sw_vers", "-productVersion"]).decode().strip()
        versions["cpu"] = command(["sysctl", "-n", "machdep.cpu.brand_string"]).decode().strip()
        versions["sdk"] = command(["xcrun", "--sdk", "macosx", "--show-sdk-version"]).decode().strip()
    else:
        cpu = Path("/proc/cpuinfo").read_text()
        model = re.search(r"^model name\s*:\s*(.+)$", cpu, re.MULTILINE)
        versions["cpu"] = model[1] if model else platform.machine()
    return versions


def runner_info():
    label = os.environ.get("BENCHMARK_RUNNER")
    if not label:
        return {}
    hosts = {"ubuntu-24.04": ("Linux", "x86_64"), "macos-15": ("Darwin", "arm64")}
    if hosts.get(label) != (platform.system(), platform.machine()):
        raise ValueError("invalid benchmark runner label")
    return {"runner": label, "logical_cpus": os.cpu_count()}


def blood_version(driver):
    version = command([driver, "--version"]).decode().strip()
    if version.split()[:2] != ["blood", BLOOD_PIN]:
        raise ValueError(f"expected Blood {BLOOD_PIN}, found {version}")
    return version


def tools(opts):
    return dict(host_tools(opts), current=blood_version(opts.blood))


def port_name(kernel, variant="strict"):
    if (variant, kernel) == ("simd", "spectral-norm"):
        return "spectral_norm_simd.lyr"
    return kernel.replace("-", "_") + ".lyr"


def port_hashes(folder, kernel, variant="strict"):
    if folder == HERE:
        paths = sorted(HERE.glob("*.lyr"))
    else:
        paths = [folder / port_name(kernel, variant), folder / "cli.lyr"]
        if kernel in ("nbody", "spectral-norm"):
            paths.append(folder / "decimal.lyr")
    return {str(p.relative_to(HERE)): digest(p.read_bytes()) for p in paths}


def families(name, opts):
    if opts.include_variants:
        return [family for family, cases in VARIANTS.items() if name in cases]
    return [opts.variant]


def ports(family):
    return HERE if family == "strict" else HERE / "variants"


def implementations(name, opts):
    for family in families(name, opts):
        source = ports(family) / port_name(name, family)
        relative = Path("benches/clbg-kernels/lyren") / source.relative_to(HERE)
        for driver_label, driver in lyren_drivers(opts).items():
            if family != "strict" and driver_label == "lyren-baseline":
                continue
            label = driver_label if family == "strict" else f"{driver_label}-{family}"
            yield label, driver, lyren_source(driver_label, opts, source, relative)


def build(row, opts, work):
    name = row["name"]
    package = work / name
    shutil.copytree(SUITE / name, package)
    executables = {}

    def target(label):
        path = work / f"{name}-{label}"
        executables[label] = path
        return path

    flags = ["-O3", TARGET]
    if name == "mandelbrot":
        flags.append("-ffp-contract=off")
    c = SUITE / row["source_c"]
    command(["clang", *flags, c, "-lm", "-o", target("c")])

    blood = [opts.blood, "--db", work / f"{name}.db"]
    command([*blood, "load", "."], cwd=package)
    command([*blood, "check", "."], cwd=package)
    command([*blood, "lint", "."], cwd=package)
    release = [*blood, "build", "--release", row["entry"]]
    command([*release, "-o", target(BLOOD)], cwd=package)
    if opts.thin:
        command([*release, "--lto=thin", "-o", target(f"thin-{BLOOD_PIN}")], cwd=package)

    for label, driver, of in implementations(name, opts):
        path = work / f"{name}-{label}"

        def built(driver=driver, path=path, of=of):
            command([driver, "check", "--dialect", "full", of], cwd=work)
            command([driver, "build", "--dialect", "full", of, "--out", path], cwd=work)

        if build_lyren(label, name, built):
            executables[label] = path
    return executables, flags


def lyren_drivers(opts):
    drivers = {"lyren": opts.lyr}
    if opts.compare_lyr:
        drivers["lyren-candidate"] = opts.compare_lyr
    if opts.previous_ports:
        drivers["lyren-previous"] = opts.lyr
    if opts.baseline_lyr:
        drivers["lyren-baseline"] = opts.baseline_lyr
    return drivers


def lyren_source(label, opts, source, relative):
    """What a driver builds. The baseline builds the ports of its own time, at the same
    place in that checkout, since the language has changed since."""
    if label == "lyren-previous":
        return opts.previous_ports / relative
    if label != "lyren-baseline":
        return source
    return opts.baseline_sources / relative


def build_lyren(label, program, built):
    """Run the build of one Lyren driver. A port may take what the baseline does not have
    yet, and then it has no baseline; any other driver has to build it."""
    try:
        built()
    except (subprocess.CalledProcessError, FileNotFoundError) as error:
        if label != "lyren-baseline":
            raise
        why = getattr(error, "stdout", b"") + getattr(error, "stderr", b"")
        print(f"  {program}: the baseline does not build the port: {why[:300]!r}",
              flush=True)
        return False
    return True


def checked(exe, args, expected=None, *, scrub=False, canon=None):
    """Run once. canon drops what may differ between runs before the output is compared."""
    env = dict(os.environ)
    if scrub:
        env["BLOOD_RT_SCRUB"] = "1"
    cmd = [exe, *map(str, args)]
    start = time.perf_counter_ns()
    run = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True,
                         env=env, timeout=180)
    ns = time.perf_counter_ns() - start
    if run.returncode or run.stderr:
        raise ValueError(f"{exe.name} {args} exited {run.returncode}: {run.stderr[:400]!r}")
    data = canon(run.stdout) if canon else run.stdout
    if expected is not None and data != expected:
        raise ValueError(f"{exe.name} {args}: {digest(data)} != {digest(expected)}")
    return ns, data


def verify(row, programs, cases=CASES):
    """Run each program once at each size. Without an argument it has the default size; the
    default as an argument is what the measurement runs and compares."""
    name, default, scrub = row["name"], row["n"], row["scrub_n"]
    _, expected = checked(programs["c"], [])
    if digest(expected) != row["stdout_sha256"]:
        raise ValueError(f"{name}: C differs from the upstream SHA-256: {digest(expected)}")
    for label, exe in programs.items():
        if label == "c":
            continue
        checked(exe, [], expected)
        if name == "spectral-norm":
            checked(exe, [0], b"NaN\n")
        rejected = list(INVALID)
        if label.startswith("lyren"):
            above = LIMITS[name] + 1
            rejected.extend([str(above), f"+{above}", "-", "+-1", str(2**63), str(2**64 - 1)])
        for arg in rejected:
            p = subprocess.run([exe, arg], stdin=subprocess.DEVNULL,
                               capture_output=True, timeout=5)
            if p.returncode != 2 or p.stdout or not p.stderr:
                raise ValueError(f"{exe.name} did not reject {arg!r} with status 2")
    if name == "spectral-norm":
        # C's printf spelling of 0/0 is implementation-dependent.
        _, nan = checked(programs["c"], [0])
        if nan.lower() not in (b"nan\n", b"-nan\n"):
            raise ValueError(f"c 0: expected a NaN, got {nan!r}")
        print(f"  zero input: c {nan!r}, Blood and Lyren b'NaN\\n'", flush=True)
    for n in [*cases[name], "+01", scrub]:
        _, control = checked(programs["c"], [int(n)])
        for label, exe in programs.items():
            if label != "c":
                blood = label.startswith(("blood-", "thin-"))
                checked(exe, [n], control, scrub=blood and n == scrub)
    print(f"PASS {name} N={default} {len(expected)} bytes {digest(expected)}", flush=True)
    return expected


def program_flags(label, flags):
    if label == "c":
        return flags + ["-lm"]
    if label.startswith(("blood-", "thin-")):
        return ["--release"] + (["--lto=thin"] if label.startswith("thin-") else [])
    return ["build", "--dialect", "full"]


def describe(exe, label, flags):
    if label.startswith("lyren") and not DARWIN:
        # The program for Linux has no sections, so strip refuses it.
        stripped = exe
    else:
        stripped = exe.with_suffix(exe.suffix + ".stripped")
        command(["strip", "-o", stripped, exe])
    return dict(bytes=exe.stat().st_size, stripped_bytes=stripped.stat().st_size,
                sha256=digest(exe.read_bytes()), flags=flags)


def perf_stat(exe, args):
    with tempfile.NamedTemporaryFile("r") as counts:
        run = subprocess.run(["perf", "stat", "-x", ";", "-e", "instructions:u",
                              "-o", counts.name, "--", exe, *map(str, args)],
                             stdin=subprocess.DEVNULL, capture_output=True, timeout=180)
        report = counts.read()
    for line in report.splitlines():
        cells = line.split(";")
        if len(cells) > 2 and cells[2].startswith("instructions") and cells[0].isdigit():
            return run, int(cells[0])
    return run, None


@cache
def can_count():
    # A denied perf launch can stop before exec. Probe with a separate process so
    # the first program still gets exactly the same warmup as all the others.
    if DARWIN:
        return True
    if not shutil.which("perf"):
        return False
    try:
        # Some virtual counters accept the event but report only a few dozen instructions.
        steps = 10000
        probe, count = perf_stat(sys.executable, ["-I", "-S", "-c",
                                                   f"for i in range({steps}): pass"])
    except (OSError, subprocess.TimeoutExpired) as error:
        print(f"  Counter probe failed: {error}", flush=True)
        return False
    if probe.returncode or probe.stderr or count is None or count < steps:
        print("  No instruction counts on this runner", flush=True)
        return False
    return True


def counters(exe, args, expected, canon=None):
    if not DARWIN:
        run, count = perf_stat(exe, args)
        if run.returncode or run.stderr:
            raise ValueError(f"{exe.name} {args} exited {run.returncode}: {run.stderr[:400]!r}")
        if (canon(run.stdout) if canon else run.stdout) != expected:
            raise ValueError(f"{exe.name}: output changed during counter collection")
        return {"instructions": count} if count else {}
    run = subprocess.run(["/usr/bin/time", "-lp", exe, *map(str, args)],
                         stdin=subprocess.DEVNULL, capture_output=True,
                         check=True, timeout=180)
    if (canon(run.stdout) if canon else run.stdout) != expected:
        raise ValueError(f"{exe.name}: output changed during counter collection")
    fields = {
        "maximum resident set size": "peak_rss_bytes",
        "instructions retired": "instructions",
        "cycles elapsed": "cycles",
    }
    result = {}
    for line in run.stderr.decode().splitlines():
        pair = line.strip().split(maxsplit=1)
        if len(pair) == 2 and pair[1] in fields:
            result[fields[pair[1]]] = int(pair[0])
    return result


def measure(programs, args, expected, opts, log, canon=None):
    """Time rounds of all programs in alternating order: at most opts.runs, and none more
    once MIN_RUNS of them have taken opts.budget seconds together. Returns the summary and
    the number of rounds."""
    samples = {label: [] for label in programs}
    counted = {}
    order = list(programs)
    spent = 0.0
    count = opts.warmup > 0 and can_count()
    for index in range(-opts.warmup, opts.runs):
        if index >= MIN_RUNS and spent >= opts.budget:
            break
        for label in order if index % 2 == 0 else reversed(order):
            before = os.getloadavg()[0]
            # The last warmup round is not timed, so it can carry the counting wrapper.
            if index == -1 and count:
                start = time.perf_counter_ns()
                counted[label] = counters(programs[label], args, expected, canon)
                ns, data = time.perf_counter_ns() - start, expected
            else:
                ns, data = checked(programs[label], args, expected, canon=canon)
            record = {
                "round": index, "warmup": index < 0, "implementation": label,
                "wall_ns": ns, "stdout_sha256": digest(data),
                "load_1m_before": before, "load_1m_after": os.getloadavg()[0],
            }
            print(json.dumps(record), file=log, flush=True)
            if index >= 0:
                samples[label].append(ns / 1e6)
                spent += ns / 1e9
    summary = {}
    width = max(18, max(map(len, programs)))
    for label, values in samples.items():
        median = statistics.median(values)
        mad = statistics.median(abs(x - median) for x in values)
        summary[label] = dict(median_ms=median, mad_ms=mad,
                              minimum_ms=min(values), maximum_ms=max(values),
                              **counted.get(label, {}))
        print(f"  {label:{width}} {median:10.3f} ms   MAD {mad:.3f} ms", flush=True)
    rounds = len(samples[order[0]])
    print(f"  {rounds} rounds", flush=True)
    return summary, rounds


def positive(arg):
    n = int(arg)
    if n <= 0:
        raise argparse.ArgumentTypeError("must be positive")
    return n


def evidence_folder(output, prefix):
    if output:
        folder = output.resolve()
        folder.mkdir(parents=True, exist_ok=False)
        return folder
    Path(".work").mkdir(exist_ok=True)
    return Path(tempfile.mkdtemp(prefix=prefix, dir=".work")).resolve()


def add_baseline(parser):
    parser.add_argument("--previous-ports", type=Path,
                        help="build the previous ports with the current compiler")
    parser.add_argument("--previous-revision", help="commit containing those ports")
    parser.add_argument("--baseline-lyr", type=Path,
                        help="driver of a fixed revision, measured in the same rounds")
    parser.add_argument("--baseline-revision", help="the revision of that driver")
    parser.add_argument("--baseline-sources", type=Path,
                        help="a checkout of this repository with the ports that it builds")
    parser.add_argument("--baseline-ports", help="the commit of that checkout")


def take_baseline(parser, opts):
    if bool(opts.previous_ports) != bool(opts.previous_revision):
        parser.error("supply --previous-ports and --previous-revision together")
    if opts.previous_ports:
        opts.previous_ports = opts.previous_ports.resolve(strict=True)
        # Compare sources rather than changing both the compiler and the port.
        opts.baseline_lyr = None
        return
    given = [opts.baseline_lyr, opts.baseline_revision, opts.baseline_sources,
             opts.baseline_ports]
    if any(given) and not all(given):
        parser.error("supply all four --baseline options together")
    if opts.baseline_lyr:
        opts.baseline_lyr = opts.baseline_lyr.resolve(strict=True)
        opts.baseline_sources = opts.baseline_sources.resolve(strict=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("verify", "bench"))
    parser.add_argument("--lyr", required=True, type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--blood", required=True, type=Path, help=argparse.SUPPRESS)
    parser.add_argument("--compare-lyr", type=Path, help="additional local Lyren driver")
    parser.add_argument("--compare-revision", help="revision or patch label for that driver")
    add_baseline(parser)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--variant", choices=VARIANTS, default="strict",
                        help="run only this family of Lyren ports against the references")
    choice.add_argument("--include-variants", action="store_true",
                        help="measure every available family in the same rounds")
    parser.add_argument("--thin", action="store_true", help="add separate ThinLTO rows")
    parser.add_argument("--runs", type=positive, default=10, help="most measured rounds")
    parser.add_argument("--budget", type=positive, default=15,
                        help=f"seconds of measured time after which {MIN_RUNS} rounds are enough")
    parser.add_argument("--warmup", type=positive, default=1)
    parser.add_argument("--keep-binaries", action="store_true", help="retain verified programs")
    parser.add_argument("--output", type=Path, help="new directory for raw results")
    parser.add_argument("kernels", nargs="*", metavar="KERNEL", help=", ".join(CASES))
    opts = parser.parse_intermixed_args()
    if bool(opts.compare_lyr) != bool(opts.compare_revision):
        parser.error("supply --compare-lyr and --compare-revision together")
    if opts.compare_lyr:
        opts.compare_lyr = opts.compare_lyr.resolve(strict=True)
    take_baseline(parser, opts)
    available = VARIANTS[opts.variant]
    names = opts.kernels or list(available)
    if not set(names).issubset(available) or len(set(names)) != len(names):
        parser.error(f"choose distinct {opts.variant} kernels from " + ", ".join(available))
    if opts.variant != "strict":
        # The baseline revision only has the original scalar ports.
        opts.baseline_lyr = None
    path = os.environ["PATH"]
    runner = runner_info()
    rows = manifest()
    folder = evidence_folder(opts.output, "clbg-")
    print(f"Local evidence: {folder}", flush=True)
    revision = os.environ["LYREN_REVISION"]
    with tempfile.TemporaryDirectory(prefix="clbg-") as root:
        work = Path(root).resolve() / ".work"
        work.mkdir()
        os.environ.clear()
        os.environ.update(LYREN_REVISION=revision, PATH=path, HOME=str(work), TMPDIR=str(work),
                          LC_ALL="C", BLOOD_CPU=CPU, BLOOD_JOBS="3")
        context = dict(
            system=platform.system(), machine=platform.machine(), release=platform.release(),
            **runner, tools=tools(opts), mode=opts.mode, locked=False, publishable=False,
            reference="0e90979cd3e180ba52350dc0aea21c9154237f90",
            blood_cpu=CPU, blood_jobs=3, thin=opts.thin, driver_sha256=digest(Path(__file__).read_bytes()),
            manifest_sha256=digest((SUITE / "bench.toml").read_bytes()),
        )
        print(json.dumps(context["tools"]), flush=True)
        if opts.variant != "strict":
            print(f"Experimental {opts.variant} ports. The strict baseline is excluded.")
        if opts.mode == "bench":
            print("Directional only. Unlocked whole processes, alternating order, no wins.")
        for name in names:
            row = rows[name]
            programs, flags = build(row, opts, work)
            selected = families(name, opts)
            controls = list(dict.fromkeys(n for family in selected for n in VARIANTS[family][name]))
            expected = verify(row, programs, {name: controls})
            details = dict(
                context, kernel=name, n=row["n"],
                source_sha256=port_hashes(ports(opts.variant), name, opts.variant),
                scope=row["tier"] if opts.variant == "strict" else f"experimental-{opts.variant}",
                stdout_sha256=digest(expected), stdout_bytes=len(expected),
                controls=controls + ["+01"], scrub_n=row["scrub_n"],
                reference_sha256={key: digest((SUITE / row[key]).read_bytes())
                                  for key in ("source_blood", "source_c")},
                programs={label: describe(exe, label, program_flags(label, flags))
                          for label, exe in programs.items()},
            )
            if opts.variant != "strict":
                details["reference_scope"] = row["tier"]
            if opts.include_variants:
                details["variants"] = {
                    f"lyren-{family}": dict(scope=f"experimental-{family}",
                                            source_sha256=port_hashes(ports(family), name, family))
                    for family in selected if family != "strict"
                }
            if opts.keep_binaries:
                dest = folder / "bin"
                dest.mkdir(exist_ok=True)
                for exe in programs.values():
                    shutil.copy2(exe, dest)
            if opts.mode == "bench":
                details.update(started=datetime.now(timezone.utc).isoformat(),
                               max_runs=opts.runs, budget_s=opts.budget, warmup=opts.warmup,
                               timer="perf_counter_ns", order="alternating forward/reverse")
                with (folder / f"{name}.jsonl").open("x") as log:
                    details["summary"], details["runs"] = measure(
                        programs, [row["n"]], expected, opts, log)
            (folder / f"{name}.json").write_text(json.dumps(details, indent=2) + "\n")


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        print(error, file=sys.stderr)
        sys.stderr.buffer.write(error.stdout + error.stderr)
        sys.exit(1)
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        sys.exit(str(error))
