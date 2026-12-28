# The other Lyren ports

[`run.py`](run.py) builds the Lyren ports of [compile-time](../../benches/compile-time/)
(heapsort and sieve), [smhasher3-hash](../../benches/smhasher3-hash/),
[csv](../../benches/csv/) and [bvr41](../../benches/bvr41/) next to their reference programs,
checks them and times whole processes. It uses the helpers of the
[CLBG runner](../../benches/clbg-kernels/lyren/run.py).

## Run

From the root of the repository:

```sh
nix run .#verify-ports                            # outputs only, no timing
nix run .#bench-ports -- --output "$PWD/results"  # one receipt for each program
nix run .#verify-ports -- csv bvr41               # some suites only
```

## Conventions

- Every program gives the published values of its suite before anything is timed: the
  golden output of compile-time, the SHA-256 of `verify` of the hash, `sums.tsv` of csv and
  bvr41. The benchmark workloads of the hash have no published value, so C and Lyren have to
  agree.
- The flags are those of each suite, read from its files. On Apple silicon the CPU is that
  of the CLBG runner.
- Rust is built with `rustc` from single files, so that no crate has to be fetched. Only
  `rust_naive` of csv is measured for that reason.
- csv is checked in all three modes and timed in `parse`, one pass for each process.
- The Rust half of bvr41 times its rows inside of one process. The Lyren port runs one
  kernel for each process, so [`bvr_std_one.rs`](bvr_std_one.rs) includes the reference
  file unchanged and runs one row. Both times include making the input.
- A kernel that the port gets is measured without a change here. To compare it below the
  reference size as well, list it in `BVR_SIZED`.
