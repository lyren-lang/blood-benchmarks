# The other Lyren ports

[`run.py`](run.py) builds the Lyren ports of [compile-time](../../benches/compile-time/)
(heapsort, sieve, mandelbrot and nbody), [smhasher3-hash](../../benches/smhasher3-hash/),
[csv](../../benches/csv/), [bvr41](../../benches/bvr41/), the float half of
[float-url](../../benches/float-url/), the PNG decoding of
[image](../../benches/image/) and the DOM parsing of [toml](../../benches/toml/) next to
their reference programs, checks them and times
whole processes. It uses the helpers of the
[CLBG runner](../../benches/clbg-kernels/lyren/run.py).

## Implementations

| Suite | Measured next to Lyren | Not measured |
| --- | --- | --- |
| compile-time | C, Rust, Go, Blood | |
| smhasher3-hash | C, Blood | |
| csv | Rust (`rust_naive`) | The Blood drivers need `pkg/csv` of [anomalyco/blood](https://github.com/anomalyco/blood) and are written for an older standard library than that of current releases, so they do not load. The other Rust parsers need crates. |
| bvr41 | Rust (standard library) | The Blood half is `bench/bvr` of anomalyco/blood, which is not in this repository. The Rust half with crates needs them. |
| float-url | C++ (`fast_float`), Blood | |
| image | C (libpng), Blood | |
| toml | Rust (`toml` 1.2.3), Go | The Blood driver names a commit of `pkg/toml` that anomalyco/blood does not have, and later ones rename its types, so it does not load. The other Rust parsers are not measured. |

Blood is the release of the CLBG runner, built with `build --release`. It is the latest one
of anomalyco/blood; see [the pins](../../benches/clbg-kernels/lyren/README.md#the-latest-lyren-and-blood). The
receipts hold the exact version.

## Run

Use [GitHub Actions](../../BENCHMARKS.md) for development measurements.
To check outputs or reproduce a run with Nix, start from the repository root.

```sh
nix run .#verify-ports                            # outputs only, no timing
nix run .#bench-ports -- --output "$PWD/results"  # one receipt for each program
nix run .#verify-ports -- csv bvr41               # some suites only
nix run .#bench-ports -- --runs 5 --budget 5 csv  # fewer rounds
```

## Check heapsort

The compile-time port sorts the same 500,000 unsigned words as the other
implementations. During a sift it moves the larger child up and writes the
displaced word only at its final position. A tie selects the left child.

`nix run .#verify-ports -- compile-time` also builds a separate driver for
the current Lyren sort. It checks every output word against Python's
`sorted` for short heaps containing duplicates and unsigned extremes, and
for ascending, descending and alternating inputs around powers of two.
The timed program still generates its input and prints the full FNV digest.
The signed BVR-41 port has its own implementation.

## Check the two sieves

The standard port marks every multiple from each prime's square in an initially
zeroed byte array, as in C. The size is known before the run, so there is no
growing vector. Eight adjacent flags fit in one word. The top byte of each
product counts primes or sums their offsets within the group. These sums are
at most 8 and 28. The remaining positions are counted individually.

The separate `lyren-odd` experiment counts two once and skips even candidates.
It uses the same storage and never marks an even byte. Run
`nix run .#verify-ports -- --sieve-trial compile-time` to check both entry
points against trial division at small bounds and against the full reference
output. To measure them, choose `trial=sieve` in GitHub Actions. A previous
revision supplies the standard port only. The ordinary suite and the published
charts include only the standard port.

## Conventions

- After a warmup round come 3 to 10 measured ones: no new round starts once 3 of them have
  taken 15 seconds together. Each receipt holds how many there were.
- Every program gives the published values of its suite before anything is timed: the
  golden output of compile-time, the SHA-256 of `verify` of the hash, `sums.tsv` of csv and
  bvr41, `parity_stdout` of float-url. The benchmark workloads of the hash have no published
  value, so all programs have to agree.
- The flags are those of each suite, read from its files. On Apple silicon the CPU is that
  of the CLBG runner.
- compile-time mandelbrot prints a digest of every pixel. Its C program is built with
  `-ffp-contract=off` and its Go program with `-gcflags=-d=fmahash=n`, since a fused
  multiply-add changes the digest and clang and Go fuse by default. Rust does not fuse.
- image ports the two PNG decodes of `run.sh`, the only rows with an exact check against
  both rivals. JPEG, VP8, VP8L and the encoders have no Lyren port. Lyren has no inflate
  module for its full dialect, so the port brings its own. It reads 8-bit RGBA alone,
  which is what the corpus has. Before timing, every program also has to decode small
  pictures that use all five row filters and refuse a damaged one. A separate
  check encodes known pixels with values around the byte boundaries, crosses
  the 5,504-byte Adler-32 block boundary and compares each raw RGBA dump to
  the original pixels. The C driver generates the corpus on each host.
  Blood builds `pkg/image` at the release commit
  recorded with its compiler in [blood.json](../../benches/clbg-kernels/lyren/blood.json).
  Blood 0.0.26 requires a dependency declaration for `image`. Only the temporary
  build manifest adds it. The receipt hashes both manifests and the unchanged driver.
  Nixpkgs supplies libpng, libjpeg-turbo and libwebp.
- toml ports the DOM parse tier, not the CST edits. The port is a full TOML 1.0 parser:
  before timing it has to accept every valid and refuse every invalid case of TOML 1.0 in
  `toml-test`, and each workload has to print what `bench.toml` publishes by its BLAKE3
  digest, as every program does. The files come from the commits that `run.sh` names and
  have to match `corpus.sha256`. [`corpora.nix`](corpora.nix) fetches them, the crates and
  the Go modules by their digests, and `lyren.yml` keeps them between runs.
- The Rust program of toml in the chart parses with `toml` 1.2.3 into
  `toml::de::DeTable`, which borrows from the input. It is `rtoml12-detable` of the suite
  and the fastest of its two drivers of that crate, not the owned `toml::Table`, which
  the receipts hold as `rust-owned`. The other Rust drivers of the suite are not built.
  The Go program is that of the suite, with `BurntSushi/toml` 1.6.0 and a
  `map[string]any`. The port is a parser written for this comparison, without a library's
  error messages, serialization or editing, so a lead is one in the DOM parse tier alone.
- The runners are shared and nothing locks their clock. Where the chart shows `≈`, the
  two medians differ by no more than their median absolute deviations together, and this
  claims no lead for either side. A small lead that is not marked may still swap between
  runs or hosts.
- float-url takes `fast_float.h` of the release that its
  [`BUILD.md`](../../benches/float-url/BUILD.md) names, pinned by its digest. The input comes
  from `data/gen.py` into a temporary folder and has to have the SHA-256 of `bench.toml`.
- Rust is built with `rustc` from single files, so that no crate has to be fetched. Only
  `rust_naive` of csv is measured for that reason.
- csv is checked in all three modes and timed in `parse`, one pass for each process.
- The Rust half of bvr41 times its rows inside of one process. The Lyren port runs one
  kernel for each process, so [`bvr_std_one.rs`](bvr_std_one.rs) includes the reference
  file unchanged and runs one row. Both times include making the input.
- A kernel that the port gets is measured without a change here. To compare it below the
  reference size as well, list it in `BVR_SIZED`.

## The baseline

Every job also measures a fixed state before, in the same rounds as now: the compiler of
the input `lyren-baseline` of `flake.nix` with the ports of the input `baseline-ports`, a
commit of this repository. The language has changed since, so the old compiler cannot
build the ports of today. Before against now is therefore the gain of the compiler and of
the ports together. The runners have more than one kind of processor, and a ratio of one
run cannot be compared with that of another, so only these two numbers of one job say
whether Lyren got faster. A program that was not ported then has no baseline. On Linux the instructions of each program are those that `perf stat`
counts in user space, where the runner gives it the counter; the log says if it does not.

## Designs that differ

The programs of a row give the same output, and not all of them get there in the same way.
The chart marks these with a dagger. Every other program has the design of its Lyren port,
and each does its work on one thread. [`gen_lyren.py`](../gen_lyren.py) writes this list.

<!-- designs -->
| Suite | Program | Language | Difference from the Lyren port |
| --- | --- | --- | --- |
| clbg-kernels | binary-trees | C | takes each node from malloc; the port has the allocator of Lyren |
| clbg-kernels | binary-trees | Blood | takes each node from the allocator of Blood |
| clbg-kernels · tuned | fannkuch-redux | C, Blood | the tuned port caches the first item and unrolls swaps |
| clbg-kernels · tuned | mandelbrot | C, Blood | the tuned port advances two pixel orbits together |
| clbg-kernels · tuned | spectral-norm | C, Blood | the tuned port shares input loads across five rows |
| clbg-kernels · simd | nbody | C, Blood | uses scalar component arrays while the port pairs bodies in SIMD lanes |
| clbg-kernels · simd | spectral-norm | C, Blood | evaluates matrix rows in scalar loops; the port divides pairs of denominators across sixteen rows in 128-bit SIMD lanes while preserving each row's summation order |
| compile-time | nbody | C, Rust, Go, Blood | keeps an array of five bodies in scalar loops; the port packs body pairs into 128-bit SIMD registers in encounter order |
| smhasher3-hash | all | C, Blood | reads whole words from a buffer that is allocated once; the port puts each word together from bytes and grows its buffer |
| csv | all | Rust | allocates and frees a String for each field; the port slices unescaped fields zero-copy, reuses one scratch buffer for escaped quotes and folds fields inline |
| bvr41 | map_u64_lookup | Rust | std HashMap with SipHash; the port has env.std.hash_map with hash.mix |
| bvr41 | vec_push_pop | Rust | its Vec reallocates; the arena of the port keeps the buffers it outgrew |
| bvr41 | str_split_lines | Rust | reserves the input text at once; the port grows it in an arena |
| float-url | float-parse | Blood, C++ | parses bytes with Eisel-Lemire; the port checks that the file is UTF-8 first and takes the parser of the standard library of its revision |
| image | all | C, Blood | decodes every kind of PNG with a library; the port has its own inflate and reads the 8-bit RGBA of the corpus |
| toml | all | Rust | builds the borrowed toml::de::DeTable of toml 1.2 in BTreeMaps, not the owned toml::Table; the port copies the text once, keeps the order of the entries and hashes only large tables |
| toml | all | Go | BurntSushi/toml decodes into a map[string]any; the port keeps the entries in the order of the text in nodes of its own |
<!-- /designs -->
