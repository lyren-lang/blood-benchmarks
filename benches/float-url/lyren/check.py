"""Compare the Lyren port with float() of Python, value by value and as a digest."""

import pathlib
import struct
import subprocess
import sys
import tempfile
from decimal import Decimal, getcontext

MASK = (1 << 64) - 1


def word(text):
    return struct.unpack("<Q", struct.pack("<d", float(text)))[0]


def halfway(low):
    """The exact decimal texts below, at and above the middle of two neighbors."""
    getcontext().prec = 2000
    below = struct.unpack("<d", struct.pack("<Q", low))[0]
    above = struct.unpack("<d", struct.pack("<Q", low + 1))[0]
    middle = format((Decimal(below) + Decimal(above)) / 2, "f")
    if "." not in middle:
        middle += ".0"
    last = str(int(middle[-1]) - 1) if middle[-1] != "0" else None
    texts = [middle, middle + "1", middle + "0" * 900 + "1"]
    if last is not None:
        texts.append(middle[:-1] + last + "9" * 30)
    return texts + ["-" + text for text in texts]


def edges():
    texts = [
        "0", "-0", "-0.0", "0.0e999999", "1", "-1", "0.1", "1e22", "1e23", "1e-22",
        "1e-23", "9007199254740991", "9007199254740992", "9007199254740993",
        "9007199254740995", "4503599627370495.5", "4503599627370496.5",
        "18446744073709551615", "18446744073709551616",
        "9223372036854775807", "123456789012345678901234567890",
        "5e-324", "4.9e-324", "-5e-324", "2.4703282292062327e-324",
        "2.4703282292062328e-324", "2.47e-324", "2.48e-324", "1e-323", "1e-324",
        "1e-400", "-1e-400", "1e-99999999999999999999",
        "2.2250738585072009e-308", "2.2250738585072011e-308",
        "2.2250738585072012e-308", "2.2250738585072014e-308",
        "1.7976931348623157e308", "1.7976931348623158e308",
        "1.7976931348623159e308", "1.8e308", "-1.8e308", "1e308", "1e309",
        "1E+308", "1e99999999999999999999", "0." + "0" * 400 + "1e400",
        "1" + "0" * 400 + "e-400", "7.2057594037927933e16",
    ]
    lows = [
        0, 1, 2, 0x000FFFFFFFFFFFFE, 0x000FFFFFFFFFFFFF, 0x0010000000000000,
        0x3FEFFFFFFFFFFFFF, 0x3FF0000000000000, 0x3FF0000000000001,
        0x433FFFFFFFFFFFFF, 0x4340000000000000, 0x7FEFFFFFFFFFFFFE,
    ]
    return texts + [text for low in lows for text in halfway(low)]


def digest(words):
    xor = total = 0
    for w in words:
        xor ^= w
        total = (total + w) & MASK
    return f"count={len(words)} xor={xor:016x} sum={total:016x}\n"


def output(*command):
    return subprocess.run(command, check=True, capture_output=True, text=True).stdout


def compare(name, texts, float_bin, bits_bin, folder):
    path = folder / name
    path.write_text("".join(text + "\n" for text in texts), encoding="ascii")
    got = output(bits_bin, path).splitlines()
    want = [word(text) for text in texts]
    wrong = [
        (text, g, f"{w:016x}")
        for text, g, w in zip(texts, got, want)
        if g != f"{w:016x}"
    ]
    if len(got) != len(want) or wrong:
        sys.exit(f"{name}: {len(got)} of {len(want)} lines, {len(wrong)} wrong: {wrong[:5]}")
    if output(float_bin, path) != digest(want):
        sys.exit(f"{name}: the digest differs")
    print(f"PASS {name}: {len(want)} values")


def main():
    if len(sys.argv) != 4:
        sys.exit("usage: check.py FLOAT_BINARY BITS_BINARY floats.txt")
    float_bin, bits_bin, source = sys.argv[1:]
    with open(source, encoding="ascii") as lines:
        head = [next(lines).rstrip("\n") for _ in range(1000)]
    with tempfile.TemporaryDirectory() as folder:
        folder = pathlib.Path(folder)
        compare("head.txt", head, float_bin, bits_bin, folder)
        compare("edges.txt", edges(), float_bin, bits_bin, folder)


if __name__ == "__main__":
    main()
