# Lyren on the CLBG kernels

The five kernels of [`clbg-kernels`](../BUILD.md) in [Lyren](https://github.com/ubugeeei-prod/lyren),
with the same algorithm, problem size, output and command line as the Blood and C programs next
to them. Each program is single-threaded and computes everything at run time.

## Run

Use [Blacksmith CI](../../../BENCHMARKS.md) to time a branch or compare runner sizes.
For output checks and independent reproduction, run Nix from the repository root.

```sh
nix run .#verify                       # all five kernels, no timing
nix run .#verify -- nbody              # one of them
nix run .#bench                        # verify, then measure
nix run .#bench -- --runs 5 --budget 5 mandelbrot
```

With an existing nixpkgs package set, [package.nix](../../../package.nix) also works
without enabling flakes. The default package provides `lyren-verify`. Its `bench`,
`verify-ports` and `bench-ports` attributes provide the other runners.

```nix
let
  suite = pkgs.callPackage ./package.nix { };
in
suite.bench
```

Both entry points use the compiler and baseline sources pinned in
[flake.lock](../../../flake.lock). The first run builds the pinned Lyren compiler from source. That takes a
while, and later runs start at once. Results go to a new folder in `.work/`, or to the one
that `--output` names: one JSON file for each kernel, and every sample as a line of JSON.

To put a local compiler next to the pinned one, name its driver and a label for it:

```sh
nix run .#bench -- --compare-lyr /path/to/lyr --compare-revision my-patch nbody
```

The workflow [lyren.yml](../../../.github/workflows/lyren.yml) does the same on a Linux and a
Mac runner after a change here. Start it by hand to measure another commit of Lyren beside the
pinned one:

```sh
gh workflow run lyren.yml --repo ubugeeei-prod/blood-benchmarks -f candidate=COMMIT
```

Each run has a summary and downloadable samples. Candidate runs leave the published
results alone. After both hosts finish, a run of the pinned compilers on `main` publishes
the [tables, charts and samples](https://github.com/ubugeeei-prod/blood-benchmarks/tree/benchmarks)
on the independent `benchmarks` branch. The README links to its PNG. The
[interactive report](https://ubugeeei-prod.github.io/blood-benchmarks/) also shows the
processor, number of rounds and raw observations for each workload.

To check the last publication locally, run these commands from the repository root.

```sh
git fetch origin benchmarks
report=$(mktemp -d)
git archive FETCH_HEAD | tar -x -C "$report"
python3 -B harness/lyren_results.py "$report" --check
python3 -B harness/test_lyren_publish.py "$report"
```

[The generator](../../../harness/lyren_results.py) checks the samples against each
receipt before writing the HTML, Markdown and SVG. Run it without `--check` to rebuild
them. Use `nix run .#render -- INPUT.svg OUTPUT.png` for the PNG. The publication test
uses a disposable local Git repository.

## The latest Lyren and Blood

Once a day, and on a manual start on `main`, the workflow moves two pins:

- Blood, to the latest release of `anomalyco/blood` that is no prerelease. The Lyren
  benchmarks keep their own pins. [`.blood-version`](../../../.blood-version) selects the compiler for the original suites.
  [`blood.json`](blood.json) names the release and the SHA-256 of its two archives, as GitHub
  gives them. The binary archives omit `pkg/image`, so the same file pins the release's
  source commit and its unpacked hash. Nix checks all three downloads.
- Lyren, to the newest commit of `ubugeeei-prod/lyren` `main` after the pinned one whose checks
  `check`, `bootstrap` and `native` passed, if there is one.

The successful run records its source revision, the two repository defaults and both
measured versions in [pins.json](https://github.com/ubugeeei-prod/blood-benchmarks/blob/benchmarks/pins.json).
CI carries each measured version forward until its default changes on `main`. Local
builds use the defaults in the checkout. To reproduce the CI compilers in a clean
checkout of the measured revision, apply the published pins before running Nix.
For reports moved out of the old history, `source` still records the original commit.
Check out `reproduction` when present. It has the same ports and harness and points
to the same baseline sources in the new history.

```sh
pins="$report/pins.json"
bash harness/lyren_ports/apply_pins.sh \
  "$(jq -r .defaults.blood.version "$pins")" "$(jq -c .measured.blood "$pins")" \
  "$(jq -r .defaults.lyren "$pins")" "$(jq -r .measured.lyren "$pins")"
```

A failed build, an output mismatch, a missing job or a late run leaves the previous
publication in place. A completed run still reports the revision it measured if
`main` has moved in the meantime. Only a new report triggers a Pages deployment
from the benchmark workflow. Comment delivery is independent. A scheduled run with
unchanged sources and pins skips measurement.

## Experimental ports

The default command runs the five strict ports. A full CI run adds the tuned and
SIMD ports with `--include-variants`. Each kernel shares its C and Blood binaries,
controls and alternating rounds across families. The raw samples identify each
implementation. The report separates the families and shows the historical
baseline only with the strict ports. A single-family trial can still run alone.

```sh
nix run .#verify -- --variant tuned
nix run .#verify -- --variant simd
nix run .#verify -- --include-variants
nix run .#bench -- --variant tuned spectral-norm
nix run .#bench -- --variant simd --thin nbody
```

The same options work with `lyren-verify` and `lyren-bench` from `package.nix`.
Each family has its own labels, scope and source hashes. The C and Blood programs
are unchanged and keep the reference scope. They check output and provide local
context. Comparing across these scopes cannot establish a win. The historical Lyren
baseline only has the original ports, so separate experimental runs omit it.

| Family | Port | What changes |
| --- | --- | --- |
| `tuned` | [fannkuch-redux](variants/fannkuch_redux.lyr) | Use 32-bit arrays for permutations, work and counters. Keep the first item across flips and unroll two inner swaps. |
| `tuned` | [spectral-norm](variants/spectral_norm.lyr) | Share each input load among five rows or columns. Convert denominators with `f64.round`, preserve the order of each sum and finish the tail one row at a time. |
| `tuned` | [mandelbrot](variants/mandelbrot.lyr) | Fill the output buffer up front. Count down two orbits together until one escapes. Finish the other pixel and any odd tail with the scalar loop. |
| `simd` | [nbody](variants/nbody.lyr) | Pair the Sun with Jupiter and Saturn with Uranus. Pack Neptune's x and y components together. Keep positions, velocities and masses in the loop arguments and apply each body's four changes in order. |
| `simd` | [spectral-norm](variants/spectral_norm_simd.lyr) | Divide pairs of denominators for sixteen independent rows or columns. Keep the original summation order in each lane. |

For the SIMD spectral norm, each gap between consecutive denominators grows
by one per input. For a matrix of dimension `n`, the largest divisor is at
`(n-1, n-1)` and equals `2*n*n - 2*n + 1`. All divisors are exact in `f64`
through `n = 2^26`. The update after the last division in the final column
can reach `2*n*n + 1` and round, but the loop discards it. Larger dimensions
and incomplete groups use the scalar formula. The five-row scalar port stays
available under `tuned`.
When comparing previous sources, select a revision that already contains the
requested implementation.

The [argument reader](variants/cli.lyr) and [decimal formatter](variants/decimal.lyr)
keep these programs on the direct Coda path. The original helper modules can
select a fallback compiler which rejects SIMD fields. The formatter splits an
83-bit product between two words and rounds once, with ties to even. Verification
includes invalid arguments, partial batches, byte padding and the full output of
the reference program. Add `--keep-binaries` to retain the executables for inspection.

## Pins

| Part | Version |
| --- | --- |
| Reference sources | `anomalyco/blood-benchmarks` at `0e90979` |
| Lyren | The revision in [flake.nix](../../../flake.nix) |
| Blood | The release that [`blood.json`](blood.json) pins |
| C | `clang -O3`. Apple's from the Xcode tools on a Mac, and that of nixpkgs on Linux |
| Processor | `apple-m1` on a Mac and `x86-64-v3` on Linux, for Blood and C |

Lyren has no option for a processor. A run records the versions, the hashes of the compilers,
sources and programs, the flags and the load.

## What is checked

For each kernel [run.py](run.py) builds in a fresh folder and then requires:

- the SHA-256 of `bench.toml` for the C program at the default size, and the same bytes from
  every other program. The check runs the default without an argument, and the measurement runs
  it with one
- the same bytes as C at smaller sizes including partial rows and bytes and with `BLOOD_RT_SCRUB=1` for Blood
- status 2, no output and a message for nine malformed arguments, and for Lyren also for a size
  above its limit with and without a plus sign, malformed signs, and values at the signed
  and unsigned 64-bit boundaries

`spectral-norm 0` is the one difference: C prints `nan`, and Blood and Lyren print `NaN`.

## What is measured

Whole processes from start to exit, in alternating order, with the output compared each time.
After a warmup round come 3 to 10 measured ones: no new round starts once 3 of them have taken
15 seconds together, and each receipt holds how many there were. On a Mac the warmup launch
gives the instructions, cycles and peak memory. On Linux the driver checks
`perf stat` on a separate Python loop. A missing count or fewer instructions than
loop iterations gives every program a normal warmup without a count. A zero count
during a checked warmup is also omitted. Compilation is outside the timer.

These runs are **directional**. They hold no lock and are not a result under
[METHODOLOGY.md](../../../METHODOLOGY.md), which asks for Linux on x86-64, the pinned
`clang-23` and paired intervals. Do not compare them with the tables of this repository, which
come from another machine.

## Differences from the reference programs

- `binary-trees` takes its nodes from the default allocator. An arena would belong into
  `binary-trees-arena`.
- `nbody` keeps the seven arrays of the reference. Lyren never contracts `x * y + z`, and
  `clang` does by default in `nbody` and `spectral-norm`.
- `fannkuch-redux` and `spectral-norm` keep their arrays in growable vectors and lend them as
  slices to the loops. Each index is checked.
- The largest sizes are 20 for `fannkuch-redux`, 16,000 for `mandelbrot`, 30 for
  `binary-trees`, 1,000,000,000 for `spectral-norm` and 4,294,967,295 for `nbody`.

## Platforms

`aarch64-darwin` has been checked on an Apple M5 Max and on the M1 runner, and `x86_64-linux` on
the runner for Linux. There are no other platforms.
