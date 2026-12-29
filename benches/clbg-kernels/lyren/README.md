# Lyren on the CLBG kernels

The five kernels of [`clbg-kernels`](../BUILD.md) in [Lyren](https://github.com/ubugeeei-prod/lyren),
with the same algorithm, problem size, output and command line as the Blood and C programs next
to them. Each program is single-threaded and computes everything at run time.

## Run

Nix is the only tool to install. From the root of this repository:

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
gh workflow run lyren.yml -f candidate=COMMIT
```

The tables are in the summary of the run and the samples in its artifacts. After a run of the
pinned compiler on `main`, the workflow also puts the files into `results/lyren/` and draws the
chart in the main README from them with [gen_lyren.py](../../../harness/gen_lyren.py).

## The latest Lyren and Blood

Once a day, and on a manual start on `main`, the workflow moves two pins:

- Blood, to the latest release of `anomalyco/blood` that is no prerelease. The Lyren
  benchmarks do not use `.blood-version`, which belongs to the other suites.
  [`blood.json`](blood.json) names the release and the SHA-256 of its two archives, as GitHub
  gives them, and Nix checks the downloads against them.
- Lyren, to the newest commit of `ubugeeei-prod/lyren` `main` after the pinned one whose checks
  `check`, `bootstrap` and `native` passed, if there is one.

The run measures with the new pins, and they are committed together with the receipts, after
every program passed its checks on both hosts. A new version that does not build a program, or
gives a wrong output, leaves the run red and the old pins and numbers in place. A scheduled run
with nothing new ends after these questions. The receipts hold the versions that were run.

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
- the same bytes as C at six to ten smaller sizes and with `BLOOD_RT_SCRUB=1` for Blood
- status 2, no output and a message for nine malformed arguments, and for Lyren also for a size
  above its limit

`spectral-norm 0` is the one difference: C prints `nan`, and Blood and Lyren print `NaN`.

## What is measured

Whole processes from start to exit, in alternating order, with the output compared each time.
After a warmup round come 3 to 10 measured ones: no new round starts once 3 of them have taken
15 seconds together, and each receipt holds how many there were. On a Mac the warmup launch
gives the instructions, cycles and peak memory. Compilation is not in any number.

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
