"""The PNG decode workloads of benches/image: the Lyren port next to the C driver with
libpng and the Blood driver with pkg/image."""

import os
from pathlib import Path
import random
import re
import shlex
import shutil
import subprocess
import zlib

# The other rows of run.sh decode JPEG and WebP or encode, which have no Lyren port.
PICTURES = ("photo_4k", "ui_4k")
# Small pictures whose rows take all five filters, the first row too. The corpus need not.
SHAPES = ((1, 1), (1, 7), (7, 1), (2, 2), (33, 17), (300, 200))


def chunk(kind, data):
    body = kind + data
    return len(data).to_bytes(4, "big") + body + zlib.crc32(body).to_bytes(4, "big")


def picture(width, height, seed, letters, level):
    """A PNG of 8-bit RGBA whose filtered rows are these letters, so that any filter and
    any row make a picture. Few letters give copies in the packed data."""
    rng = random.Random(seed)
    raw = bytearray()
    for _ in range(height):
        raw.append(rng.randrange(5))
        raw += bytes(rng.choice(letters) for _ in range(width * 4))
    head = width.to_bytes(4, "big") + height.to_bytes(4, "big") + bytes([8, 6, 0, 0, 0])
    packed = zlib.compress(bytes(raw), level)
    third = len(packed) // 3 + 1
    parts = [packed[i:i + third] for i in range(0, len(packed), third)]
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", head)
            + b"".join(chunk(b"IDAT", part) for part in parts) + chunk(b"IEND", b""))


def controls(folder, built, agree):
    """Every program decodes the small pictures the same way and refuses a damaged one."""
    made = []
    for index, (width, height) in enumerate(SHAPES):
        for name, letters, level in (("any", range(256), 6), ("few", b"\x00\x01\xff", 9),
                                     ("raw", range(256), 0)):
            path = folder / f"{name}-{width}x{height}.png"
            path.write_bytes(picture(width, height, index * 3 + level, letters, level))
            agree(built, ["dec", 1, "-", path])
            made.append(path.name)
    content = bytearray((folder / made[-1]).read_bytes())
    content[-20] ^= 1
    damaged = folder / "damaged.png"
    damaged.write_bytes(content)
    for exe, _ in built.values():
        run = subprocess.run([exe, "dec", "1", "-", damaged], capture_output=True,
                             timeout=60)
        if run.returncode == 0 or run.stdout:
            raise ValueError(f"{exe.name} decoded a damaged picture")
    return made + [damaged.name]


def blood_driver(suite, clbg):
    """The driver of the suite with pkg/image, staged as run.sh stages it."""
    exe = suite.out("imgbench", "blood")
    space = suite.work / "blood-image"
    source = suite.opts.blood_source
    packages = ["std", "pkg/image", "pkg/color", "pkg/abi", "pkg/verify"]
    for name in packages:
        if (source / name).is_dir():
            shutil.copytree(source / name, space / name, copy_function=shutil.copyfile)
    shutil.copytree(suite.folder / "blood", space / "bench",
                    copy_function=shutil.copyfile)
    # The folders of the Nix store are read-only, and so are their copies.
    for folder, _, _ in os.walk(space):
        os.chmod(folder, 0o755)
    # The reference predates Blood's requirement to name imported packages.
    manifest = space / "bench/package.blood"
    text = manifest.read_text()
    if not re.search(r"^\s*deps:", text, re.MULTILINE):
        declaration = '    src: "."'
        if text.splitlines().count(declaration) != 1:
            raise ValueError("unexpected imgbench manifest")
        manifest.write_text(text.replace(declaration, declaration + '\n    deps: [Dep { name: "image" }]'))
    suite.sources["staged/imgbench/package.blood"] = clbg.digest(manifest.read_bytes())
    (space / "workspace.blood").write_text(
        'Workspace { members: ["std", "pkg/**", "bench"] }\n')
    blood = [suite.opts.blood, "--db", suite.work / "blood-image.db"]
    env = dict(os.environ, BLOOD_STD_STORE="0", BLOOD_OBJ_CACHE="0")
    clbg.command([*blood, "load", "--stage-only", "."], cwd=space, env=env)
    clbg.command([*blood, "--frozen", "build", "--release", "imgbench.main", "-o", exe],
                 cwd=space, env=env)
    suite.uses(*sorted((suite.folder / "blood").glob("*.blood")))
    return exe, ["build", "--release"]


def image(suite, clbg, agree, native):
    script = (suite.folder / "run.sh").read_text()
    words = re.search(r'^"\$\{CC:-clang\}" (.+?) c/main\.c (.+?) -o ', script,
                      re.MULTILINE)
    iterations = dict(re.findall(r"^run_bb dec_(\w+)_png .*? dec (\d+) -", script,
                                 re.MULTILINE))
    flags = native(words[1].split()) + shlex.split(suite.opts.image_libs) + words[2].split()

    built = suite.lyren("imgbench", suite.folder / "lyren" / "main.lyr")
    built["c"] = suite.c("imgbench", suite.folder / "c" / "main.c", flags)
    built[clbg.BLOOD] = blood_driver(suite, clbg)

    folder = suite.work / "image-data"
    folder.mkdir()
    checked = controls(folder, built, agree)
    # The C driver makes the corpus. It calls sin and cos, so its bytes are those of this
    # host, and the receipts hold their digests.
    clbg.command([built["c"][0], "gen", folder])
    for name in PICTURES:
        path = folder / f"{name}.png"
        args = ["dec", int(iterations[name]), "-", path]
        expected = agree(built, args)
        case = suite.case(f"dec_{name}_png", built, args, expected, checked)
        case["source_sha256"][path.name] = clbg.digest(path.read_bytes())
        yield case
