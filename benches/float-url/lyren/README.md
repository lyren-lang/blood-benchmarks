# Lyren on float parsing

[`float.lyr`](float.lyr) is a port of the Blood program of `float-parse` in
[`float-url`](../bench.toml) to [Lyren](https://github.com/ubugeeei-prod/lyren), with the same
input, arguments and output. `url-parse` has no port.

Like the Blood program, it takes the parser of its standard library, `env.std.num.f64.parse`.
It reads the file once, cuts it into lines with `env.std.text.lines` and folds the bits of
every value into the digest.

## Run

With a `lyr` on `PATH`, from this directory:

```sh
python3 ../data/gen.py ../data/generated
lyr build --dialect full float.lyr --out float_lyren
./float_lyren ../data/generated/floats.txt
```

The line has to be `parity_stdout` of [bench.toml](../bench.toml).

## Check

[`bits.lyr`](bits.lyr) prints the bits of each value. [`check.py`](check.py) compares them,
and the digest of `float.lyr`, with `float()` of Python for the first 1,000 lines of the input
and for subnormals, both ends of the exponent and halfway cases.

```sh
lyr build --dialect full bits.lyr --out bits_lyren
python3 check.py ./float_lyren ./bits_lyren ../data/generated/floats.txt
```

## Differences from the Blood program

- The parser takes digits on both sides of a point and no `inf` or `nan`, so `1.` and `.5` are
  errors. The inputs of this benchmark have neither.
- The file is read as a text. A file that is no UTF-8 fails as a whole, where Blood counts
  the bad lines.
- A number with more than 15 or so digits takes a 128-bit division bit by bit, and one far from
  1 takes long arithmetic. The parser has no Eisel-Lemire step, so it retires many more
  instructions than the parser of Blood.

## Checked

On `aarch64-darwin`, the input of `bench.toml` and the corpus of `gen.py --hard` give the
expected lines. CI checks and times the input of `bench.toml` on Linux and macOS with
[`harness/lyren_ports/`](../../../harness/lyren_ports/README.md). `check.py` is not run there.
