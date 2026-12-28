#!/usr/bin/env python3
"""Draw the Lyren charts in site/charts/ from the receipts in results/lyren/.

    python3 harness/gen_lyren.py            # write the charts
    python3 harness/gen_lyren.py --check    # exit 1 if a committed one is stale
    nix run .#render -- SVG PNG             # the picture that the README shows
    python3 harness/gen_lyren.py --comment URL --run URL --owner LOGIN
                                            # Markdown of the comment on the measured commit

SVG in a README fails in some GitHub apps. The SVG is the source that --check compares,
and the PNG is rendered from it.

Every ratio is the median time of the rival over the median time of Lyren, so a longer bar
means that Lyren takes less time. The first chart has the CLBG kernels, the second one the
other ports, which is left out until both hosts have receipts for them.

The receipts are the unmodified artifacts of .github/workflows/lyren.yml, one folder for
each runner. Every number in the charts comes from them.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from html import escape
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHART = "site/charts/00-lyren-clbg.svg"
PORTS_CHART = "site/charts/00-lyren-ports.svg"
HOSTS = ("linux-x86_64", "macos-arm64")
KERNELS = ("binary-trees", "fannkuch-redux", "mandelbrot", "spectral-norm", "nbody")
# Each rival keeps its colour in both charts. Lyren is the reference line.
C = ("c", "C", "#00a888")
BLOOD = ("blood-0.0.25", "Blood 0.0.25", "#d95926")
RUST = ("rust", "Rust", "#9887ef")
GO = ("go", "Go", "#d28e05")
CLBG_RIVALS = (C, BLOOD)
PORT_RIVALS = (C, RUST, GO)
GROUPS = (("compile-time", "compile-time"), ("smhasher3-hash", "rapidhash V3"),
          ("csv", "csv, parse mode"), ("bvr41", "bvr41, against the Rust standard library"))
PORTS_TITLE = "The other Lyren ports against C, Rust and Go"
SANS = "Inter, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, 'SF Mono', Menlo, Consolas, monospace"
LEFT, RIGHT = 72, 1208
BACK = "#0a0b0f"
# A label may stand on the line for Lyren.
HALO = {"stroke": BACK, "stroke_width": "6", "paint_order": "stroke"}

Docs = dict[str, dict[str, Any]]


def picture(chart: str) -> str:
    return chart.removesuffix(".svg") + ".png"


def load(root: pathlib.Path) -> dict[str, Docs]:
    hosts = {}
    for host in HOSTS:
        folder = root / "results" / "lyren" / host
        docs = {k: json.loads((folder / f"{k}.json").read_text()) for k in KERNELS}
        first = docs[KERNELS[0]]
        for name, doc in docs.items():
            if doc["mode"] != "bench" or doc["kernel"] != name:
                raise ValueError(f"{host}/{name}: not a measurement of this kernel")
            if doc["tools"] != first["tools"] or doc["runs"] != first["runs"]:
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
        found = {path.stem: json.loads(path.read_text()) for path in folder.glob("*.json")}
        if not found:
            raise ValueError(f"{host}: no receipt of the ports, but another host has them")
        docs = dict(sorted(found.items(), key=port_order))
        first = next(iter(docs.values()))
        for name, doc in docs.items():
            if doc["mode"] != "bench" or name != f"{doc['suite']}-{doc['program']}":
                raise ValueError(f"{host}/{name}: not a measurement of this program")
            if doc["tools"] != first["tools"] or doc["runs"] != first["runs"]:
                raise ValueError(f"{host}/{name}: from another run than the other ports")
        if first["tools"]["lyren"] != revision:
            raise ValueError(f"{host}: the ports and the kernels measured different revisions")
        hosts[host] = docs
    if len({tuple(docs) for docs in hosts.values()}) != 1:
        raise ValueError("the hosts measured different ports")
    return hosts


def median(doc: dict[str, Any], label: str) -> float:
    return doc["summary"][label]["median_ms"]


def ratio(doc: dict[str, Any], label: str) -> float:
    return median(doc, label) / median(doc, "lyren")


def times(value: float) -> str:
    return f"{value:.2f}×" if value >= 0.1 else f"{value:.3f}×"


def ms(value: float) -> str:
    return f"{value:,.0f} ms" if value >= 100 else f"{value:.1f} ms"


def headline(hosts: dict[str, Docs]) -> str:
    ahead = [k for k in KERNELS if all(ratio(d[k], "c") > 1 for d in hosts.values())]
    return f"Lyren takes less time than C on {len(ahead)} of {len(KERNELS)} CLBG kernels"


def text(x: float, y: float, body: str, size: int, fill: str, **extra: str) -> str:
    attrs = "".join(f' {k.replace("_", "-")}="{v}"' for k, v in extra.items())
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}"{attrs}>{escape(body)}</text>'


def bar(x: float, y: float, width: float, height: float, fill: str) -> str:
    r = min(4.0, width)
    return (f'<path d="M{x:g} {y:g}h{width - r:.2f}a{r:.2f} {r:.2f} 0 0 1 {r:.2f} {r:.2f}'
            f'v{height - 2 * r:.2f}a{r:.2f} {r:.2f} 0 0 1 -{r:.2f} {r:.2f}h-{width - r:.2f}z" '
            f'fill="{fill}"/>')


def system_name(doc: dict[str, Any]) -> str:
    return "macOS arm64" if doc["system"] == "Darwin" else "Linux x86-64"


def lyren_link(revision: str) -> str:
    return f"[`{revision[:9]}`](https://github.com/ubugeeei-prod/lyren/commit/{revision})"


def toolchain(tools: dict[str, Any]) -> str:
    found = [tools["cpu"], tools["clang"]]
    if "rustc" in tools:
        found.append(" ".join(tools["rustc"].split()[:2]))
    if "go" in tools:
        found.append(tools["go"].replace("go", "go ", 1))
    return " · ".join(found)


def panel(host: str, groups: list[tuple[str, list[tuple[str, dict[str, Any]]]]],
          series: tuple[tuple[str, str, str], ...], plot: int, top: float,
          scale: float) -> tuple[list[str], float]:
    """One host: a row for each program with a bar for each rival that it has. Returns the
    elements and the lower end of the last row."""
    first_doc = groups[0][1][0][1]
    out = [text(LEFT, top, system_name(first_doc), 18, "#f4f4f5", font_weight="600"),
           text(max(plot, 220), top, host, 14, "#a1a1aa")]
    first = y = top + 44
    line = plot + scale
    rows = []
    for heading, programs in groups:
        if heading:
            rows.append(text(LEFT, y + 6, heading, 13, "#a1a1aa", font_family=MONO))
            y += 24
        start = y - 8
        for name, doc in programs:
            found = [s for s in series if s[0] in doc["summary"]]
            height = len(found) * 18
            rows.append(text(LEFT, y + height / 2 + 4, name, 16, "#e4e4e7"))
            for place, (label, _, colour) in enumerate(found):
                value, at = ratio(doc, label), y + place * 18
                rows.append(bar(plot, at, max(value * scale, 2), 16, colour))
                end = plot + value * scale + 12
                if end < line < end + 50:
                    end = line + 12
                rows.append(text(end, at + 13, times(value), 14, "#f4f4f5",
                                 font_family=MONO, font_weight="600", **HALO))
                note = f"{ms(median(doc, label))} vs Lyren {ms(median(doc, 'lyren'))}"
                rows.append(text(end + 66, at + 13, note, 13, "#a1a1aa", **HALO))
            y += height + 22
        # The baseline runs beside the bars only, not through the next heading.
        rows.append(f'<path d="M{plot} {start:g}V{y - 16:g}" stroke="#52525b"/>')
    bottom = y - 16
    out.append(f'<path d="M{line:g} {first - 8:g}V{bottom:g}" stroke="#d4d4d8" '
               'stroke-width="1.5" stroke-dasharray="6 4"/>')
    out.append(text(line, first - 14, "Lyren = 1.0×", 13, "#d4d4d8", text_anchor="middle"))
    out += rows
    return out, bottom


def draw(hosts: dict[str, Docs], *, kicker: str, title: str, checked: str,
         series: tuple[tuple[str, str, str], ...], plot: int, source: str,
         groups: dict[str, list[tuple[str, list[tuple[str, dict[str, Any]]]]]]) -> str:
    docs = [doc for found in hosts.values() for doc in found.values()]
    most = max(ratio(doc, label) for doc in docs for label, _, _ in series
               if label in doc["summary"])
    scale = (RIGHT - plot - 270) / max(most, 1)
    first = next(iter(hosts[HOSTS[0]].values()))
    revision = first["tools"]["lyren"][:9]
    out = [text(LEFT, 72, f"{kicker} · LYREN {revision.upper()}", 13, "#a1a1aa",
                font_family=MONO, letter_spacing="1.5"),
           text(LEFT, 118, title, 34, "#fafafa", font_weight="600"),
           text(LEFT, 152, "Median time of the rival ÷ median time of Lyren, for whole "
                "processes. Beyond the dashed line, Lyren takes less time.", 16, "#d4d4d8"),
           text(LEFT, 176, f"Directional: shared CI runners, no lock, {first['runs']} runs. "
                f"{checked}", 16, "#d4d4d8")]
    x = LEFT
    for _, name, colour in series:
        out.append(f'<rect x="{x}" y="196" width="12" height="12" rx="3" fill="{colour}"/>')
        out.append(text(x + 20, 207, name, 14, "#d4d4d8"))
        x += 40 + 9 * len(name)
    top = 256.0
    for host in HOSTS:
        tools = next(iter(hosts[host].values()))["tools"]
        elements, bottom = panel(toolchain(tools), groups[host], series, plot, top, scale)
        out += elements
        top = bottom + 56
    height = int(top) + 6
    out.append(text(LEFT, height - 24, f"Source: {source}", 13, "#a1a1aa"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="{height}" '
            f'viewBox="0 0 1280 {height}" font-family="{SANS}" role="img">\n'
            f'<title>{escape(title)}</title>\n'
            f'<rect width="1280" height="{height}" fill="{BACK}"/>\n' + "\n".join(out) + "\n</svg>\n")


def draw_clbg(hosts: dict[str, Docs]) -> str:
    groups = {host: [("", [(kernel, docs[kernel]) for kernel in KERNELS])]
              for host, docs in hosts.items()}
    return draw(hosts, kicker="CLBG-KERNELS", title=headline(hosts),
                checked="Every output matched the SHA-256 of the suite.", series=CLBG_RIVALS,
                plot=220, source="results/lyren/*/*.json", groups=groups)


def port_groups(docs: Docs) -> list[tuple[str, list[tuple[str, dict[str, Any]]]]]:
    """The programs by suite, each suite with its tier: tiers stay apart."""
    groups = []
    for suite, heading in GROUPS:
        programs = [doc for doc in docs.values() if doc["suite"] == suite]
        if programs:
            groups.append((f"{heading} · {programs[0]['scope']}",
                           [(doc["program"], doc) for doc in programs]))
    return groups


def draw_ports(hosts: dict[str, Docs]) -> str:
    return draw(hosts, kicker="LYREN PORTS", title=PORTS_TITLE,
                checked="Every program gave the published values of its suite first.",
                series=PORT_RIVALS, plot=260, source="results/lyren/*/ports/*.json",
                groups={host: port_groups(docs) for host, docs in hosts.items()})


def charts(root: pathlib.Path) -> list[tuple[str, str | None]]:
    """Each chart with its SVG, or with None if it has no receipts and must not exist."""
    hosts = load(root)
    ports = load_ports(root, hosts)
    return [(CHART, draw_clbg(hosts)),
            (PORTS_CHART, None if ports is None else draw_ports(ports))]


def readme_lines(root: pathlib.Path) -> list[str]:
    hosts = load(root)
    revision = hosts[HOSTS[0]][KERNELS[0]]["tools"]["lyren"]
    lines = [f"![{headline(hosts)}]({picture(CHART)})", "",
             f"[Lyren](benches/clbg-kernels/lyren/) at {lyren_link(revision)}, measured on shared "
             "CI runners. These numbers are directional and not a result under "
             "[METHODOLOGY.md](METHODOLOGY.md). Raw samples: [`results/lyren/`](results/lyren/).", ""]
    if load_ports(root, hosts) is not None:
        lines += [f"![{PORTS_TITLE}]({picture(PORTS_CHART)})", "",
                  "Ports of [compile-time](benches/compile-time/), "
                  "[smhasher3-hash](benches/smhasher3-hash/), [csv](benches/csv/) and "
                  "[bvr41](benches/bvr41/), measured by "
                  "[`harness/lyren_ports/`](harness/lyren_ports/run.py) in the same way. "
                  "Directional as well.", ""]
    return lines


def table(header: list[str], labels: int, rows: list[list[str]]) -> list[str]:
    """A Markdown table whose first `labels` columns are text and the rest numbers."""
    return ["| " + " | ".join(header) + " |",
            "|" + " --- |" * labels + " ---: |" * (len(header) - labels),
            *("| " + " | ".join(row) + " |" for row in rows)]


def cells(doc: dict[str, Any], rivals: tuple[tuple[str, str, str], ...]) -> list[str]:
    found = doc["summary"]
    values = [f"{median(doc, label):,.1f}" if label in found else "–"
              for label in ("lyren", *(label for label, _, _ in rivals))]
    return values + [times(ratio(doc, label)) if label in found else "–"
                     for label, _, _ in rivals]


def columns(rivals: tuple[tuple[str, str, str], ...]) -> list[str]:
    return [*(f"{name} (ms)" for name in ("Lyren", *(name for _, name, _ in rivals))),
            *(f"{name} ÷ Lyren" for _, name, _ in rivals)]


def comment(root: pathlib.Path, base: str, run: str, owner: str) -> str:
    """The comment on the measured commit. base is the URL of the files of the commit that
    holds the receipts, so that the pictures stay those of this run."""
    hosts = load(root)
    ports = load_ports(root, hosts)
    first = hosts[HOSTS[0]][KERNELS[0]]
    out = ["> [!NOTE]",
           f"> 🤖 **GitHub Actions responding on behalf of {owner}**", "",
           f"Generated automatically by this [`lyren.yml` run]({run}). Every number comes "
           "from its receipts.", "",
           f"### {headline(hosts)}", "",
           f"Directional: shared runners, no lock. Lyren {lyren_link(first['tools']['lyren'])}. "
           "Medians of whole processes; above 1.00×, Lyren takes less time than the rival.", "",
           f"![{headline(hosts)}]({base}/{picture(CHART)})"]
    for host in HOSTS:
        docs = hosts[host]
        doc = docs[KERNELS[0]]
        out += ["", f"#### {system_name(doc)}", "",
                f"{toolchain(doc['tools'])} · {doc['runs']} runs", "",
                *table(["Kernel", *columns(CLBG_RIVALS)], 1,
                       [[kernel, *cells(docs[kernel], CLBG_RIVALS)] for kernel in KERNELS])]
    if ports is not None:
        out += ["", f"### {PORTS_TITLE}", "", f"![{PORTS_TITLE}]({base}/{picture(PORTS_CHART)})"]
        for host in HOSTS:
            docs = ports[host]
            doc = next(iter(docs.values()))
            out += ["", f"#### {system_name(doc)}", "",
                    f"{toolchain(doc['tools'])} · {doc['runs']} runs", "",
                    *table(["Suite", "Program", "Tier", *columns(PORT_RIVALS)], 3,
                           [[d["suite"], d["program"], d["scope"], *cells(d, PORT_RIVALS)]
                            for d in docs.values()])]
    return "\n".join(out) + "\n"


def check(root: pathlib.Path) -> int:
    stale = 0
    for chart, svg in charts(root):
        png = picture(chart)
        if svg is None:
            for path in (chart, png):
                if (root / path).exists():
                    print(f"{path} has no receipts: run python3 harness/gen_lyren.py",
                          file=sys.stderr)
                    stale = 1
        elif not (root / chart).is_file() or (root / chart).read_text() != svg:
            print(f"{chart} is stale: run python3 harness/gen_lyren.py", file=sys.stderr)
            stale = 1
        elif not (root / png).is_file():
            print(f"{png} is missing: run nix run .#render -- {chart} {png}", file=sys.stderr)
            stale = 1
        else:
            print(f"OK: {chart} matches results/lyren/.")
    return stale


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=pathlib.Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="fail if a chart is stale")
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
    if opts.check:
        return check(opts.root)
    for chart, svg in charts(opts.root):
        if svg is None:
            (opts.root / chart).unlink(missing_ok=True)
            (opts.root / picture(chart)).unlink(missing_ok=True)
        else:
            (opts.root / chart).write_text(svg)
            print(f"wrote {chart}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
