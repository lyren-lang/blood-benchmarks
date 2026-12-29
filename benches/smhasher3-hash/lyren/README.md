# Lyren on rapidhash V3

[`main.lyr`](main.lyr) is a port of the Blood program of
[`smhasher3-hash`](../bench.toml) to [Lyren](https://github.com/ubugeeei-prod/lyren), with the
same algorithm, modes, arguments and output.

## Run

With a `lyr` on `PATH`, from this directory:

```sh
lyr build --dialect full --memory 512 main.lyr --out rapidhash_lyren
./rapidhash_lyren verify | shasum -a 256
./rapidhash_lyren bench 16 40000000
```

The hash of `verify` has to be `expected_stdout_sha256` of [bench.toml](../bench.toml). There
is no timing inside of the program.

`--memory 512` is for the 64 MiB workload. A program gets 256 MiB without it, which holds a
`len` of at most 67,108,608 bytes. A larger one ends with status 3 and
`Not completed: the array space is full`.

## Differences from the reference programs

- A word of the input is made of eight bytes, which the compiler gathers into one load. The
  block loop tests a 112-byte block once, and the tail tests the steps that it reaches; a
  word outside them has its own test.
- The buffer is a growable vector, and its arena has the largest budget, 4 GiB. A vector
  doubles its room and the arena takes nothing back. The capacity of an arena is a constant,
  since the native compiler takes no capacity that is computed at run time.
- `len` is at most 4,294,967,039, so that the buffer of `len + 256` bytes has a 32-bit index.
  A larger one ends with status 2, as a malformed number does.

## Checked

On `aarch64-darwin`, `verify` has the expected hash, and `bench` prints what the C program of
[`c/`](../c/main.c) prints for the four workloads of `bench.toml`. CI checks and times it on
Linux and macOS with [`harness/lyren_ports/`](../../../harness/lyren_ports/README.md).
