#!/usr/bin/env python3
"""Keep the port guide and render the chart and tables for the benchmarks branch.

    python3 harness/gen_lyren.py          # update the list of designs
    python3 harness/gen_lyren.py --check  # check the guide without downloading measurements
    python3 harness/lyren_results.py DIR  # publish the receipts in DIR/results/lyren/
    python3 harness/gen_lyren.py --root DIR --comment URL --run URL --owner LOGIN

Every ratio is the median time of the rival over the median time of Lyren, so a longer bar
means that Lyren takes less time. The chart has a row for each CLBG kernel and each program
of the other ports, and a column for each of C, Rust, Go and Blood. The other ports are left
out until both hosts have receipts for them.

The receipts are the unmodified artifacts of .github/workflows/lyren.yml, one folder for
each runner. Every number in the chart comes from them. The workflow measures each group of
suites in a job of its own, which may run on another processor.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from html import escape
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHART = "site/charts/00-lyren-rivals.svg"
RUNNER_README = "harness/lyren_ports/README.md"
HOSTS = ("linux-x86_64", "macos-arm64")
KERNELS = ("binary-trees", "fannkuch-redux", "mandelbrot", "spectral-norm", "nbody")
KERNEL_SUITE = "clbg-kernels"
EXPERIMENTS = {
    "tuned": ("fannkuch-redux", "mandelbrot", "spectral-norm"),
    "simd": ("spectral-norm", "nbody"),
}
# Early receipts retained the manifest tier after replacing four scalar entry points.
# Relabel only those exact sources, without rewriting the archived observations.
PROMOTED = {
    "fannkuch-redux": ("tuned", "c0fa8f22389ea3d136901235c855bc8220a7250fdf150d72bbf89f440b7a8c67"),
    "mandelbrot": ("tuned", "12e28e53207580c3b5c8c0bf7da4997455d1dd6becc1fb932d3da2f5f4f9b959"),
    "nbody": ("simd", "70fdf6010456335e2ceb8e0242c7911fdcd55c34d341e82df13dcda8172b2e81"),
    "spectral-norm": ("simd", "a25ae1ac8badc3b223e3d6aa8ac14f0bb6ed78eb7fd6108e3c7cc60a1d55a851"),
}
# Each language keeps its colour and its place. Lyren is the reference line. Blood follows
# its latest release, so the receipts say which one it is.
BLOOD_LABEL = "blood"
# Lyren at a fixed revision, measured in the same rounds as the pinned one. It is no rival:
# the chart does not draw it, and only it says what Lyren was like before, since another
# run may get another processor.
BASELINE = "lyren-baseline"
RIVALS = (("c", "C", "#338ced"), ("rust", "Rust", "#e76624"), ("go", "Go", "#00a888"),
          (BLOOD_LABEL, "Blood", "#9887ef"))
# The two extra series have no bar column but still take part in the ranking.
TABLE_RIVALS = (*RIVALS, ("cpp", "C++", "#50b7f9"), ("rust-owned", "Rust owned", "#f39e5a"))
GROUPS = (("compile-time", "compile-time"), ("smhasher3-hash", "rapidhash V3"),
          ("csv", "csv, parse mode"), ("bvr41", "bvr41, against the Rust standard library"),
          ("float-url", "float-url, float parsing"), ("image", "image, PNG decoding"), ("toml", "toml, DOM parse"))
# The programs whose design is not that of the Lyren port, by suite and program; "*" stands
# for every program of a suite. The chart marks them, the comment and the README of the
# runner give the reason.
ARRAY_OF_STRUCTS = ("keeps an array of five bodies in scalar loops; the port packs "
                    "body pairs into 128-bit SIMD registers in encounter order")
SPECTRAL_SIMD = ("evaluates matrix rows in scalar loops; the port divides pairs of "
                 "denominators across sixteen rows in 128-bit SIMD lanes while preserving "
                 "each row's summation order")
WORDS = ("reads whole words from a buffer that is allocated once; the port puts each word "
         "together from bytes and grows its buffer")
PICTURES = ("decodes every kind of PNG with a library; the port has its own inflate and "
            "reads the 8-bit RGBA of the corpus")
# The pin of Lyren moves every day, so this names no step that its parser may get.
FLOATS = ("parses bytes with Eisel-Lemire; the port checks that the file is UTF-8 first and "
          "takes the parser of the standard library of its revision")
DIFFERS = {
    (KERNEL_SUITE, "binary-trees"): {
        "c": "takes each node from malloc; the port has the allocator of Lyren",
        BLOOD_LABEL: "takes each node from the allocator of Blood",
    },
    ("clbg-kernels · tuned", "fannkuch-redux"): dict.fromkeys(
        ("c", BLOOD_LABEL), "the tuned port caches the first item and unrolls swaps"),
    ("clbg-kernels · tuned", "mandelbrot"): dict.fromkeys(
        ("c", BLOOD_LABEL), "the tuned port advances two pixel orbits together"),
    ("clbg-kernels · tuned", "spectral-norm"): dict.fromkeys(
        ("c", BLOOD_LABEL), "the tuned port shares input loads across five rows"),
    ("clbg-kernels · simd", "nbody"): dict.fromkeys(
        ("c", BLOOD_LABEL), "uses scalar component arrays while the port pairs bodies in SIMD lanes"),
    ("clbg-kernels · simd", "spectral-norm"): dict.fromkeys(("c", BLOOD_LABEL), SPECTRAL_SIMD),
    ("compile-time", "nbody"): dict.fromkeys(
        ("c", "rust", "go", BLOOD_LABEL), ARRAY_OF_STRUCTS),
    ("smhasher3-hash", "*"): dict.fromkeys(("c", BLOOD_LABEL), WORDS),
    ("csv", "*"): {
        "rust": "allocates and frees a String for each field; the port slices unescaped "
                "fields zero-copy, reuses one scratch buffer for escaped quotes and folds "
                "fields inline",
    },
    ("bvr41", "map_u64_lookup"): {
        "rust": "std HashMap with SipHash; the port has env.std.hash_map with hash.mix",
    },
    ("bvr41", "vec_push_pop"): {
        "rust": "its Vec reallocates; the arena of the port keeps the buffers it outgrew",
    },
    ("bvr41", "str_split_lines"): {
        "rust": "reserves the input text at once; the port grows it in an arena",
    },
    ("float-url", "float-parse"): dict.fromkeys((BLOOD_LABEL, "cpp"), FLOATS),
    ("image", "*"): dict.fromkeys(("c", BLOOD_LABEL), PICTURES),
    ("toml", "*"): {
        "rust": "builds the borrowed toml::de::DeTable of toml 1.2 in BTreeMaps, not the "
                "owned toml::Table; the port copies the text once, keeps the order of "
                "the entries and hashes only large tables",
        "go": "BurntSushi/toml decodes into a map[string]any; the port keeps the entries "
              "in the order of the text in nodes of its own",
    },
}
# The languages that the runner measures for each suite. Receipts that lack one of them are
# from before it did, which is no missing version.
MEASURED = {
    KERNEL_SUITE: ("c", BLOOD_LABEL),
    "compile-time": ("c", "rust", "go", BLOOD_LABEL),
    "smhasher3-hash": ("c", BLOOD_LABEL),
    "csv": ("rust",),
    "bvr41": ("rust",),
    "float-url": (BLOOD_LABEL,),
    "image": ("c", BLOOD_LABEL),
    "toml": ("rust", "go"),
}
# Where a suite has a program in a language that the runner cannot build, the chart may not
# say that there is no version. The README of the runner says why it cannot.
UNBUILT = {("csv", BLOOD_LABEL): "does not build", ("toml", BLOOD_LABEL): "does not build",
           ("bvr41", BLOOD_LABEL): "not here"}
TITLE = "The Lyren ports against C, Rust, Go and Blood"
SANS = "Inter, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, 'SF Mono', Menlo, Consolas, monospace"
LEFT, RIGHT = 56, 1224
BACK = "#0a0b0f"
WINNER_INK = "#0a0b0f"
LYREN = ("lyren", "Lyren", "#a798ff")
# A row has a compact winner pill beside the name and then one column for each rival: the
# bar, and behind it the value, where neither the baseline nor the line for Lyren reaches.
NAMES, COLUMN, BAR, ROW = 300, 210, 140, 20
PILL_X, NAME_X = LEFT + 2, LEFT + 106
# A longer bar is cut and marked, so that one program does not flatten all the others.
CAP = 4.0

Docs = dict[str, dict[str, Any]]


def picture(chart: str) -> str:
    return chart.removesuffix(".svg") + ".png"


def blood_of(tools: dict[str, Any]) -> str | None:
    """The version output of the Blood of a receipt. Receipts of the other ports from before
    the pin was a file have it under the name of its row."""
    return tools.get("current") or next(
        (value for key, value in tools.items() if key.startswith("blood-")), None)


def receipt(path: pathlib.Path) -> dict[str, Any]:
    """A receipt, with the row of its release of Blood under one name."""
    doc = json.loads(path.read_text())
    release = blood_of(doc["tools"])
    if release:
        row = doc["summary"].pop(f"blood-{release.split()[1]}", None)
        if row:
            doc["summary"][BLOOD_LABEL] = row
    return doc


def blood_name(hosts: dict[str, Docs], ports: dict[str, Docs] | None) -> str:
    """The release of Blood that every receipt with one has measured."""
    found = {release.split()[1]
             for docs in (*hosts.values(), *(ports or {}).values())
             for doc in docs.values() if (release := blood_of(doc["tools"]))}
    if len(found) != 1:
        raise ValueError(f"the receipts measured these releases of Blood: {sorted(found)}")
    return f"Blood {found.pop()}"


def load(root: pathlib.Path) -> dict[str, Docs]:
    hosts = {}
    for host in HOSTS:
        folder = root / "results" / "lyren" / host
        docs = {k: receipt(folder / f"{k}.json") for k in KERNELS}
        first = docs[KERNELS[0]]
        for name, doc in docs.items():
            if doc["mode"] != "bench" or doc["kernel"] != name:
                raise ValueError(f"{host}/{name}: not a measurement of this kernel")
            if doc["tools"] != first["tools"]:
                raise ValueError(f"{host}/{name}: from another run than {KERNELS[0]}")
        hosts[host] = docs
    if len({docs[KERNELS[0]]["tools"]["lyren"] for docs in hosts.values()}) != 1:
        raise ValueError("the hosts measured different revisions of Lyren")
    return hosts


def port_order(item: tuple[str, dict[str, Any]]) -> tuple[int, int, str]:
    name, doc = item
    suites = [suite for suite, _ in GROUPS]
    # The hash workloads go by the length of their input, not by their names.
    length = int(doc["args"][1]) if doc["suite"] == "smhasher3-hash" else 0
    return suites.index(doc["suite"]), length, name


def load_ports(root: pathlib.Path, clbg: dict[str, Docs]) -> dict[str, Docs] | None:
    """The receipts of the other ports by host, or None while there are none."""
    folders = {host: root / "results" / "lyren" / host / "ports" for host in HOSTS}
    if not any(folder.is_dir() for folder in folders.values()):
        return None
    hosts = {}
    revision = clbg[HOSTS[0]][KERNELS[0]]["tools"]["lyren"]
    for host, folder in folders.items():
        found = {path.stem: receipt(path) for path in folder.glob("*.json")}
        if not found:
            raise ValueError(f"{host}: no receipt of the ports, but another host has them")
        docs = dict(sorted(found.items(), key=port_order))
        suites: dict[str, dict[str, Any]] = {}
        for name, doc in docs.items():
            if doc["mode"] != "bench" or name != f"{doc['suite']}-{doc['program']}":
                raise ValueError(f"{host}/{name}: not a measurement of this program")
            # A suite is measured in one job.
            if doc["tools"] != suites.setdefault(doc["suite"], doc["tools"]):
                raise ValueError(f"{host}/{name}: from another run than its suite")
            if doc["tools"]["lyren"] != revision:
                raise ValueError(f"{host}/{name}: another revision than the kernels")
        hosts[host] = docs
    if len({tuple(docs) for docs in hosts.values()}) != 1:
        raise ValueError("the hosts measured different ports")
    return hosts


def median(doc: dict[str, Any], label: str) -> float:
    return doc["summary"][label]["median_ms"]


def ratio(doc: dict[str, Any], label: str) -> float:
    return median(doc, label) / median(doc, "lyren")


def noise(doc: dict[str, Any], label: str) -> bool:
    """Whether the two medians are no further apart than their median absolute deviations
    together, so that neither program leads."""
    spread = doc["summary"][label]["mad_ms"] + doc["summary"]["lyren"]["mad_ms"]
    return abs(median(doc, label) - median(doc, "lyren")) <= spread


def times(value: float) -> str:
    return f"{value:.2f}×" if value >= 0.1 else f"{value:.3f}×"


def ms(value: float) -> str:
    return f"{value:,.0f} ms" if value >= 100 else f"{value:.1f} ms"


def differs(suite: str, program: str) -> dict[str, str]:
    return DIFFERS.get((suite, program)) or DIFFERS.get((suite, "*")) or {}


def text(x: float, y: float, body: str, size: int, fill: str, **extra: str) -> str:
    attrs = "".join(f' {k.replace("_", "-")}="{v}"' for k, v in extra.items())
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}"{attrs}>{escape(body)}</text>'


def bar(x: float, y: float, width: float, height: float, fill: str) -> str:
    r = min(4.0, width)
    return (f'<path d="M{x:g} {y:g}h{width - r:.2f}a{r:.2f} {r:.2f} 0 0 1 {r:.2f} {r:.2f}'
            f'v{height - 2 * r:.2f}a{r:.2f} {r:.2f} 0 0 1 -{r:.2f} {r:.2f}h-{width - r:.2f}z" '
            f'fill="{fill}"/>')


def pill_width(label: str) -> float:
    return 18.0 + 6.8 * len(label)


def winner_pill(x: float, y: float, label: str, colour: str) -> list[str]:
    width = pill_width(label)
    return [f'<rect x="{x:g}" y="{y:g}" width="{width:.1f}" height="17" rx="8.5" '
            f'fill="{colour}"/>',
            text(x + width / 2, y + 13, label, 11, WINNER_INK, font_weight="700",
                 text_anchor="middle")]


def system_name(doc: dict[str, Any]) -> str:
    return "macOS arm64" if doc["system"] == "Darwin" else "Linux x86-64"


def lyren_link(revision: str) -> str:
    return f"[`{revision[:9]}`](https://github.com/ubugeeei-prod/lyren/commit/{revision})"


def compilers(docs: list[dict[str, Any]]) -> str:
    """The C, Rust and Go compilers of the receipts, each version once."""
    found: dict[str, None] = {}
    for tools in (doc["tools"] for doc in docs):
        found[tools["clang"]] = None
        if "rustc" in tools:
            found[" ".join(tools["rustc"].split()[:2])] = None
        if "go" in tools:
            found[tools["go"].replace("go", "go ", 1)] = None
    return " · ".join(found)


def processors(groups: list[tuple[str, list[Row]]]) -> str:
    """Which suites ran on which processor."""
    found: dict[str, dict[str, None]] = {}
    for _, rows in groups:
        for suite, *_, doc in rows:
            found.setdefault(doc["tools"]["cpu"], {})[suite] = None
    return "; ".join(f"{', '.join(suites)} on {cpu}" for cpu, suites in found.items())


Row = tuple[str, str, str, dict[str, Any]]  # suite, name, note on the tier, receipt


def kernel_groups(kernels: Docs) -> list[tuple[str, list[Row]]]:
    """Give each Lyren port its own row with the same reference samples."""
    groups: dict[str, list[Row]] = {family: [] for family in ("strict", *EXPERIMENTS)}
    for name in KERNELS:
        doc = kernels[name]
        values = doc["summary"]
        variants = doc.get("variants", {})
        primary = {key: v for key, v in values.items() if key not in variants}
        old, digest = PROMOTED.get(name, ("", ""))
        source = name.replace("-", "_") + ".lyr"
        if old and doc["source_sha256"].get(source) == digest:
            if "variants" in doc:
                raise ValueError(f"{name}: experimental source labelled as strict")
            primary.pop(BASELINE, None)
            groups[old].append((KERNEL_SUITE, name, "", dict(
                doc, scope=f"experimental-{old}", summary=primary)))
        else:
            note = doc["scope"].removeprefix("strict-1to1").lstrip("-")
            groups["strict"].append((KERNEL_SUITE, name, note, dict(doc, summary=primary)))
        for label, meta in variants.items():
            family = label.removeprefix("lyren-")
            other = {k: v for k, v in primary.items() if k != BASELINE}
            other["lyren"] = values[label]
            groups[family].append((KERNEL_SUITE, name, "", dict(
                doc, summary=other, scope=meta["scope"], source_sha256=meta["source_sha256"])))
    return [(f"{KERNEL_SUITE} · {family}", rows) for family, rows in groups.items() if rows]


def group_name(suite: str, doc: dict[str, Any]) -> str:
    if suite == KERNEL_SUITE and doc["scope"].startswith("experimental-"):
        return f"{suite} · {doc['scope'].removeprefix('experimental-')}"
    return suite


def winner_of(doc: dict[str, Any]) -> tuple[str, str, str]:
    """The fastest implementation of a row: Lyren or one of its rivals."""
    found = doc["summary"]
    candidates = [item for item in (LYREN, *TABLE_RIVALS) if item[0] in found]
    lowest = min(median(doc, item[0]) for item in candidates)
    best = [item for item in candidates if median(doc, item[0]) == lowest]
    return best[0] if len(best) == 1 else ("tie", "Tie", "#e4e4e7")


def winner_tally(groups: list[tuple[str, list[Row]]]) -> list[tuple[str, str, int]]:
    """Lowest medians on a host, most frequent first."""
    order = [LYREN[0], *(label for label, _, _ in TABLE_RIVALS), "tie"]
    counts: dict[str, tuple[str, str, int]] = {}
    for _, rows in groups:
        for *_, doc in rows:
            label, name, colour = winner_of(doc)
            _, _, count = counts.get(label, (name, colour, 0))
            counts[label] = (name, colour, count + 1)
    ranked = sorted(counts.items(), key=lambda item: (-item[1][2], order.index(item[0])))
    return [(name, colour, count) for _, (name, colour, count) in ranked]


def row_groups(kernels: Docs, ports: Docs | None) -> list[tuple[str, list[Row]]]:
    """The programs by suite, each suite with its tier: tiers stay apart."""
    groups = kernel_groups(kernels)
    for suite, heading in GROUPS:
        found = [doc for doc in (ports or {}).values() if doc["suite"] == suite]
        if found:
            groups.append((f"{heading} · {found[0]['scope']}",
                           [(suite, doc["program"], "", doc) for doc in found]))
    return groups


def column(index: int) -> int:
    return LEFT + NAMES + index * COLUMN


def cut(x: float, y: float) -> str:
    """Two slits through the end of a bar that is longer than the column shows."""
    return "".join(f'<path d="M{x - at:g} {y + 12:g}l5 -12" stroke="{BACK}" '
                   'stroke-width="2.5"/>' for at in (14, 8))


def panel(heading: str, tools: str, blood: str, groups: list[tuple[str, list[Row]]],
          top: float, domain: float) -> tuple[list[str], float]:
    """One host. Returns the elements and the lower end of the last row."""
    scale = BAR / domain
    out = [text(LEFT, top, heading, 18, "#f4f4f5", font_weight="600"),
           text(LEFT + NAMES, top, tools, 13, "#a1a1aa")]
    out.append(text(LEFT, top + 20, "Lowest medians (excl. experiments)", 12, "#a1a1aa"))
    x = LEFT + 222
    primary = [(title, rows) for title, rows in groups
               if group_name(rows[0][0], rows[0][3]) == rows[0][0]]
    for name, colour, count in winner_tally(primary):
        label = f"★ {name} {count}"
        width = pill_width(label)
        out.extend(winner_pill(x, top + 7.5, label, colour))
        x += width + 8
    y = top + 44
    for index, (label, name, colour) in enumerate(RIVALS):
        x = column(index)
        name = blood if label == BLOOD_LABEL else name
        out.append(f'<rect x="{x}" y="{y - 11:g}" width="12" height="12" rx="3" '
                   f'fill="{colour}"/>')
        out.append(text(x + 18, y, name, 14, "#e4e4e7", font_weight="600"))
        out.append(text(x + scale, y + 18, "1.0×", 11, "#d4d4d8", text_anchor="middle"))
    out.append(text(RIGHT, y, "rounds", 11, "#a1a1aa", text_anchor="end"))
    y += 26
    for title, rows in groups:
        out.append(text(LEFT, y + 14, f"{title} · {rows[0][3]['tools']['cpu']}", 12,
                        "#a1a1aa", font_family=MONO))
        y += 22
        start = y
        for suite, name, note, doc in rows:
            _, winner_name, winner_colour = winner_of(doc)
            out.extend(winner_pill(PILL_X, y + 1.5, f"★ {winner_name}", winner_colour))
            out.append(text(NAME_X, y + 14, name, 14, "#e4e4e7"))
            if note:
                out.append(text(LEFT + NAMES - 14, y + 14, note, 11, "#a1a1aa",
                                text_anchor="end"))
            marked = differs(group_name(suite, doc), name)
            for index, (label, _, colour) in enumerate(RIVALS):
                x = column(index)
                if label not in doc["summary"]:
                    missing = ("not measured" if label in MEASURED[suite]
                               else UNBUILT.get((suite, label), "no version"))
                    out.append(text(x + BAR + 10, y + 14, missing, 11, "#a1a1aa"))
                    continue
                value = ratio(doc, label)
                out.append(bar(x, y + 4, max(min(value, domain) * scale, 2), 12, colour))
                if value > domain:
                    out.append(cut(x + BAR, y + 4))
                out.append(text(x + BAR + 10, y + 14,
                                ("≈ " if noise(doc, label) else "") + times(value)
                                + ("†" if label in marked else ""), 13,
                                "#f4f4f5", font_family=MONO))
            out.append(text(RIGHT, y + 14, str(doc["runs"]), 11, "#a1a1aa",
                            text_anchor="end"))
            y += ROW
        # Beside the rows only, so that no line runs through a heading.
        for index in range(len(RIVALS)):
            x = column(index)
            out.append(f'<path d="M{x} {start:g}V{y:g}" stroke="#52525b"/>')
            out.append(f'<path d="M{x + scale:g} {start:g}V{y:g}" stroke="#d4d4d8" '
                       'stroke-dasharray="4 3"/>')
        y += 6
    return out, y


def draw(hosts: dict[str, Docs], ports: dict[str, Docs] | None) -> str:
    groups = {host: row_groups(hosts[host], None if ports is None else ports[host])
              for host in HOSTS}
    values = [ratio(doc, label) for found in groups.values() for _, rows in found
              for *_, doc in rows for label, _, _ in RIVALS if label in doc["summary"]]
    domain = min(max(max(values), 1.25), CAP)
    first = hosts[HOSTS[0]][KERNELS[0]]
    measured = [doc["runs"] for found in groups.values() for _, rows in found
                for *_, doc in rows]
    least, most = min(measured), max(measured)
    runs = f"{least}" if least == most else f"{least} to {most}"
    out = [text(LEFT, 60, f"LYREN BENCHMARKS · LYREN {first['tools']['lyren'][:9].upper()}",
                13, "#a1a1aa", font_family=MONO, letter_spacing="1.5"),
           text(LEFT, 104, TITLE, 32, "#fafafa", font_weight="600"),
           text(LEFT, 136, "Median time of the rival ÷ median time of Lyren, for whole "
                "processes. Past a dashed line, Lyren takes less time.", 15, "#d4d4d8"),
           text(LEFT, 158, f"Directional: shared CI runners, no lock, {runs} measured rounds. "
                "Each program does its work on one thread.", 15, "#d4d4d8"),
           text(LEFT, 180, "† The program differs in design from the Lyren port, so the "
                f"number compares more than the two languages: see {RUNNER_README}.", 15,
                "#d4d4d8"),
           text(LEFT, 202, "≈ The two medians differ by no more than their spreads "
                "together: neither leads.", 15, "#d4d4d8"),
           text(LEFT, 224, "★ Lowest median among all current implementations, including "
                "C++ and Rust owned where measured. See the tables for their times.", 15, "#d4d4d8")]
    top = 268.0
    for host in HOSTS:
        docs = list((hosts[host] if ports is None else ports[host]).values())
        elements, bottom = panel(system_name(hosts[host][KERNELS[0]]), compilers(docs),
                                 blood_name(hosts, ports), groups[host], top, domain)
        out += elements
        top = bottom + 46
    height = int(top) + 8
    footer = "Source: the receipts in results/lyren/."
    if max(values) > domain:
        footer = f"A slit bar is longer than {domain:g}×. " + footer
    out.append(text(LEFT, height - 24, footer, 13, "#a1a1aa"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="{height}" '
            f'viewBox="0 0 1280 {height}" font-family="{SANS}" role="img">\n'
            f'<title>{escape(TITLE)}</title>\n'
            f'<rect width="1280" height="{height}" fill="{BACK}"/>\n' + "\n".join(out)
            + "\n</svg>\n")


def designs_table(keys: set[tuple[str, str]]) -> list[str]:
    """The designs that differ, of the entries of DIFFERS in keys."""
    names = {label: name.split()[0] for label, name, _ in TABLE_RIVALS}
    rows: dict[tuple[str, str, str], list[str]] = {}
    for (suite, program), found in DIFFERS.items():
        if (suite, program) in keys:
            for label, reason in found.items():
                key = suite, "all" if program == "*" else program, reason
                rows.setdefault(key, []).append(names[label])
    return table(["Suite", "Program", "Language", "Difference from the Lyren port"], 4,
                 [[suite, program, ", ".join(languages), reason]
                  for (suite, program, reason), languages in rows.items()])


def designs(root: pathlib.Path) -> str:
    """The README of the runner with the list of the designs that differ."""
    content = (root / RUNNER_README).read_text()
    head, begin, rest = content.partition("<!-- designs -->\n")
    _, end, tail = rest.partition("<!-- /designs -->\n")
    if not (begin and end):
        raise ValueError(f"{RUNNER_README}: no markers for the list of designs")
    return head + begin + "\n".join(designs_table(set(DIFFERS))) + "\n" + end + tail


def charts(root: pathlib.Path) -> str:
    hosts = load(root)
    return draw(hosts, load_ports(root, hosts))


def baseline_of(docs: list[dict[str, Any]]) -> str | None:
    """The revision of the baseline, if the receipts have one."""
    found = {doc["tools"]["baseline"] for doc in docs if BASELINE in doc["summary"]}
    if len(found) > 1:
        raise ValueError(f"the receipts measured these baselines: {sorted(found)}")
    return found.pop() if found else None


def gained(doc: dict[str, Any]) -> tuple[str, str]:
    """The baseline over Lyren now, in time and in instructions, or a dash for what was
    not measured."""
    found = doc["summary"]
    if BASELINE not in found:
        return "–", "–"
    time = ("≈ " if noise(doc, BASELINE) else "") + times(ratio(doc, BASELINE))
    counts = [found[label].get("instructions") for label in (BASELINE, "lyren")]
    return time, times(counts[0] / counts[1]) if all(counts) else "–"


def progress(found: dict[str, list[tuple[str, list[Row]]]]) -> list[str]:
    """The table of Lyren now against its baseline, a row for each program and the two
    hosts side by side, each with the processor of its job."""
    programs: dict[tuple[str, str], dict[str, dict[str, Any]]] = {}
    for host, groups in found.items():
        for _, rows in groups:
            for suite, name, _, doc in rows:
                if group_name(suite, doc) == suite:
                    programs.setdefault((suite, name), {})[host] = doc
    docs = [doc for by_host in programs.values() for doc in by_host.values()]
    revision = baseline_of(docs)
    if revision is None:
        return []
    header, rows = ["Suite", "Program"], []
    for host in found:
        system = system_name(next(by[host] for by in programs.values() if host in by))
        header += [f"{system}: time", f"{system}: instructions", f"{system}: processor"]
    for (suite, name), by_host in programs.items():
        row = [suite, name]
        for host in found:
            row += [*gained(by_host[host]), by_host[host]["tools"]["cpu"]]
        rows.append(row)
    ports = next(doc["tools"]["baseline_ports"] for doc in docs if BASELINE in doc["summary"])
    return [f"Before ÷ now of Lyren, both measured in the same job and so on the same "
            f"processor. Before is the compiler {lyren_link(revision)} with the ports of "
            f"`{ports[:9]}` of this repository; now is the pinned compiler with the ports "
            "as they are, so a gain is that of both. Above 1.00×, now takes less time or "
            "retires fewer instructions. ≈ marks medians no further apart than their median "
            "absolute deviations together. – means not measured: the baseline does not "
            "build that port, or the runner counts no instructions.", "",
            *table(header, 2, rows), ""]


REPOSITORY = "https://github.com/ubugeeei-prod/blood-benchmarks"
REPORT = "https://ubugeeei-prod.github.io/blood-benchmarks/"


def readme_lines() -> list[str]:
    raw = "https://raw.githubusercontent.com/ubugeeei-prod/blood-benchmarks/benchmarks"
    published = f"{REPOSITORY}/tree/benchmarks"
    return [f"[![{TITLE}]({raw}/{picture(CHART)})]({REPORT})", "",
            f"[Interactive results]({REPORT}) · [Tables and compiler revisions]({published}) "
            f"· [Raw samples]({published}/results/lyren) · [SVG]({raw}/{CHART})", "",
            "The latest successful Linux and macOS measurements run on shared CI hosts. "
            "These comparisons are directional. They do not establish a win under "
            "[METHODOLOGY.md](METHODOLOGY.md). "
            "Use [Blacksmith CI](BENCHMARKS.md) for development measurements. "
            "Run the [CLBG kernels](benches/clbg-kernels/lyren/) or "
            "[the other ports](harness/lyren_ports/) with Nix.", ""]


def table(header: list[str], labels: int, rows: list[list[str]]) -> list[str]:
    """A Markdown table whose first `labels` columns are text and the rest numbers."""
    return ["| " + " | ".join(header) + " |",
            "|" + " --- |" * labels + " ---: |" * (len(header) - labels),
            *("| " + " | ".join(row) + " |" for row in rows)]


def present(docs: list[dict[str, Any]]) -> list[tuple[str, str, str | None]]:
    return [rival for rival in TABLE_RIVALS if any(rival[0] in d["summary"] for d in docs)]


def cells(doc: dict[str, Any], rivals: list[tuple[str, str, str | None]],
          marked: dict[str, str]) -> list[str]:
    found = doc["summary"]
    values = [f"{median(doc, label):,.1f}" if label in found else "–"
              for label in ("lyren", *(label for label, _, _ in rivals))]
    return values + [times(ratio(doc, label)) + (" †" if label in marked else "")
                     if label in found else "–" for label, _, _ in rivals]


def columns(rivals: list[tuple[str, str, str | None]], blood: str) -> list[str]:
    names = [blood if label == BLOOD_LABEL else name for label, name, _ in rivals]
    return [*(f"{name} (ms)" for name in ("Lyren", *names)),
            *(f"{name} ÷ Lyren" for name in names)]


def report(root: pathlib.Path, image: str, intro: list[str]) -> str:
    hosts = load(root)
    ports = load_ports(root, hosts)
    first = hosts[HOSTS[0]][KERNELS[0]]
    blood = blood_name(hosts, ports)
    out = [*intro, f"Directional measurements on shared runners without a lock. "
           f"Lyren {lyren_link(first['tools']['lyren'])}. "
           "Times are whole-process medians. Above 1.00×, Lyren takes less time than the rival. "
           "`#1` names the lowest unrounded median among current implementations, ignoring the "
           "baseline; shared-runner results are indicative. "
           "Each program works on one thread. The Go runtime may collect garbage on others. "
           "A dash marks a missing implementation or an unsupported build. "
           f"See the [runner guide]({REPOSITORY}/blob/main/{RUNNER_README}).", "",
           f"![{TITLE}]({image})"]
    measured: set[tuple[str, str]] = set()
    for host in HOSTS:
        docs = hosts[host]
        doc = docs[KERNELS[0]]
        rivals = present(list(docs.values()))
        found = row_groups(docs, None if ports is None else ports[host])
        out += ["", f"#### {system_name(doc)}", "",
                compilers([row[3] for _, rows in found for row in rows]), "",
                f"Processors: {processors(found)}.", ""]
        rows = []
        for _, group in kernel_groups(docs):
            for suite, kernel, _, port in group:
                key = group_name(suite, port)
                measured.update({(key, kernel), (key, "*")})
                rows.append([kernel, port["scope"], f"**{winner_of(port)[1]}**",
                             str(port["runs"]),
                             *cells(port, rivals, differs(key, kernel))])
        out += table(["Kernel", "Tier", "#1", "Rounds", *columns(rivals, blood)], 3, rows)
        if ports is None:
            continue
        docs = ports[host]
        rivals = present(list(docs.values()))
        rows = []
        for d in docs.values():
            measured.update({(d["suite"], d["program"]), (d["suite"], "*")})
            rows.append([d["suite"], d["program"], d["scope"], f"**{winner_of(d)[1]}**",
                         str(d["runs"]),
                         *cells(d, rivals, differs(d["suite"], d["program"]))])
        out += ["", *table(["Suite", "Program", "Tier", "#1", "Rounds",
                            *columns(rivals, blood)], 4, rows)]
    against = progress({host: row_groups(hosts[host], None if ports is None else ports[host])
                        for host in HOSTS})
    if against:
        out += ["", "#### Lyren now against the baseline", "", *against[:-1]]
    out += ["", "† The design differs from that of the Lyren port:", "",
            *designs_table({key for key in DIFFERS if key in measured})]
    return "\n".join(out) + "\n"


def comment(root: pathlib.Path, base: str, run: str, owner: str) -> str:
    """Keep the picture tied to the published commit, even as the branch advances."""
    intro = ["> [!NOTE]", f"> 🤖 **GitHub Actions responding on behalf of {owner}**", "",
             f"Generated automatically by this [`lyren.yml` run]({run}). Every number comes "
             "from its receipts.", "", f"### {TITLE}", ""]
    return report(root, f"{base}/{picture(CHART)}", intro)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=pathlib.Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="fail if the design table is stale")
    parser.add_argument("--comment", metavar="URL",
                        help="print the commit comment; URL holds the published files")
    parser.add_argument("--run", metavar="URL", help="the workflow run of the comment")
    parser.add_argument("--owner", help="whom the comment is posted for")
    opts = parser.parse_args()
    if opts.comment:
        if not (opts.run and opts.owner):
            parser.error("--comment needs --run and --owner")
        print(comment(opts.root, opts.comment, opts.run, opts.owner), end="")
        return 0
    path = opts.root / RUNNER_README
    content = designs(opts.root)
    if opts.check:
        if path.read_text() != content:
            sys.exit(f"{RUNNER_README} is stale. Run python3 harness/gen_lyren.py")
    else:
        path.write_text(content)
    return 0


if __name__ == "__main__":
    sys.exit(main())
