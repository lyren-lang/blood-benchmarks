# Lyren on CSV

[`main.lyr`](main.lyr) is a port of the safe reference
[`rust_naive`](../crates/src/bin/rust_naive.rs), with its
[shared harness](../common/src/lib.rs), to
[Lyren](https://github.com/ubugeeei-prod/lyren): the same parser, modes, limits,
arguments, output and exit statuses.

## Run

With a `lyr` on `PATH`, from this directory:

```sh
lyr build --dialect full main.lyr --out csv_lyren
./csv_lyren FILE parse|fnv|sum WARMUP PASSES [MAX_FIELD] [MAX_FIELDS]
```

`FILE` is one of the workloads of `gen_data`. The `bytes`, `rows`, `fields`, `unesc` and
`hash` of the `RESULT` line have to be those of [sums.tsv](../sums.tsv). `med_ns`, `min_ns`,
`max_ns` and `passes` are times, in the format of the reference.

## Differences from the reference

- Unquoted and unescaped quoted fields are sliced zero-copy from the input buffer and folded
  inline; only quoted fields with `""` escapes copy into a single reusable scratch buffer.
  The reference allocates and frees a `String` for each field and a `Vec` for each row.
- Delimiter and quote scanning reads eight bytes at a time, skipping `str.from_utf8` on
  fields whose bytes are all below `0x80` and running full UTF-8 validation otherwise.
- An `io error` line names the cause in the words of Lyren, without the system's number.
- The clock of Lyren gave whole microseconds on macOS.
- `run.sh` does not build or check this port;
  [`harness/lyren_ports/`](../../../harness/lyren_ports/README.md) does.

## Checked

On `aarch64-darwin`, all five workloads in all three modes and the `edge_cases` fixture give
the values of `sums.tsv`. Small inputs, rejected inputs and arguments give the same result,
message and status as `rust_naive`, apart from the times and the `io error` line. CI checks
it on Linux and macOS, and times the `parse` mode.
