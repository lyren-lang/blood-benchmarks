#!/usr/bin/env python3
"""Draw site/charts/00-lyren-clbg.svg from the receipts in results/lyren/.

    python3 harness/gen_lyren.py            # write the chart
    python3 harness/gen_lyren.py --check    # exit 1 if the committed one is stale
    nix run .#render -- SVG PNG             # the picture that the README shows
    python3 harness/gen_lyren.py --comment URL --run URL --owner LOGIN
                                            # Markdown of the comment on the measured commit

SVG in a README fails in some GitHub apps. The SVG is the source that --check compares,
and the PNG is rendered from it.

The receipts are the unmodified artifacts of .github/workflows/lyren.yml, one folder for
each runner. Every number in the chart comes from them.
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
PICTURE = "site/charts/00-lyren-clbg.png"
HOSTS = ("linux-x86_64", "macos-arm64")
KERNELS = ("binary-trees", "fannkuch-redux", "mandelbrot", "spectral-norm", "nbody")
SERIES = (("lyren", "Lyren", "#3987e5"), ("blood-0.0.25", "Blood 0.0.25", "#d95926"))
SANS = "Inter, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, 'SF Mono', Menlo, Consolas, monospace"
LEFT, PLOT, RIGHT = 72, 220, 1208
BACK = "#0a0b0f"
# A label may stand on the line for C.
HALO = {"stroke": BACK, "stroke_width": "6", "paint_order": "stroke"}
ROW = 58


def load(root: pathlib.Path) -> dict[str, dict[str, Any]]:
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


def median(doc: dict[str, Any], label: str) -> float:
    return doc["summary"][label]["median_ms"]


def ratio(doc: dict[str, Any], label: str) -> float:
    return median(doc, "c") / median(doc, label)


def times(value: float) -> str:
    return f"{value:.2f}×" if value >= 0.1 else f"{value:.3f}×"


def ms(value: float) -> str:
    return f"{value:,.0f} ms"


def headline(hosts: dict[str, dict[str, Any]]) -> str:
    ahead = [k for k in KERNELS if all(ratio(d[k], "lyren") > 1 for d in hosts.values())]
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


def panel(host: dict[str, Any], top: float, scale: float) -> list[str]:
    tools = host[KERNELS[0]]["tools"]
    out = [text(LEFT, top, system_name(host[KERNELS[0]]), 18, "#f4f4f5", font_weight="600"),
           text(PLOT, top, f"{tools['cpu']} · {tools['clang']}", 14, "#a1a1aa")]
    first = top + 44
    bottom = first + len(KERNELS) * ROW - 16
    line = PLOT + scale
    out.append(f'<path d="M{line:g} {first - 8:g}V{bottom:g}" stroke="#d4d4d8" '
               'stroke-width="1.5" stroke-dasharray="6 4"/>')
    out.append(text(line, first - 14, "C = 1.0×", 13, "#d4d4d8", text_anchor="middle"))
    for index, kernel in enumerate(KERNELS):
        doc, y = host[kernel], first + index * ROW
        out.append(text(LEFT, y + 22, kernel, 16, "#e4e4e7"))
        for place, (label, name, colour) in enumerate(SERIES):
            value, at = ratio(doc, label), y + place * 18
            out.append(bar(PLOT, at, max(value * scale, 2), 16, colour))
            end = max(PLOT + value * scale, PLOT + scale if value > 0.75 else 0) + 12
            out.append(text(end, at + 13, times(value), 14, "#f4f4f5",
                            font_family=MONO, font_weight="600", **HALO))
            note = f"{ms(median(doc, label))} vs C {ms(median(doc, 'c'))}"
            out.append(text(end + 66, at + 13, note, 13, "#a1a1aa", **HALO))
    out.append(f'<path d="M{PLOT} {first - 8:g}V{bottom:g}" stroke="#52525b"/>')
    return out


def draw(hosts: dict[str, dict[str, Any]]) -> str:
    top = 236
    depth = len(KERNELS) * ROW + 84
    height = top + len(hosts) * depth + 30
    most = max(ratio(doc, label) for docs in hosts.values() for doc in docs.values()
               for label, _, _ in SERIES)
    scale = (RIGHT - PLOT - 270) / max(most, 1)
    any_doc = hosts[HOSTS[0]][KERNELS[0]]
    revision = any_doc["tools"]["lyren"][:9]
    title = headline(hosts)
    out = [text(LEFT, 72, f"CLBG-KERNELS · LYREN {revision.upper()}", 13, "#a1a1aa",
                font_family=MONO, letter_spacing="1.5"),
           text(LEFT, 118, title, 34, "#fafafa", font_weight="600"),
           text(LEFT, 152, "C median ÷ program median for whole processes. Longer is faster, "
                "and beyond the dashed line is faster than clang -O3.", 16, "#d4d4d8"),
           text(LEFT, 176, f"Directional: shared CI runners, no lock, {any_doc['runs']} runs. "
                "Every output matched the SHA-256 of the suite.", 16, "#d4d4d8")]
    x = LEFT
    for _, name, colour in SERIES:
        out.append(f'<rect x="{x}" y="196" width="12" height="12" rx="3" fill="{colour}"/>')
        out.append(text(x + 20, 207, name, 14, "#d4d4d8"))
        x += 100
    for index, host in enumerate(HOSTS):
        out += panel(hosts[host], top + 20 + index * depth, scale)
    out.append(text(LEFT, height - 24, "Source: results/lyren/*/*.json", 13, "#a1a1aa"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="{height}" '
            f'viewBox="0 0 1280 {height}" font-family="{SANS}" role="img">\n'
            f'<title>{escape(title)}</title>\n'
            f'<rect width="1280" height="{height}" fill="{BACK}"/>\n' + "\n".join(out) + "\n</svg>\n")


def readme_lines(root: pathlib.Path) -> list[str]:
    hosts = load(root)
    revision = hosts[HOSTS[0]][KERNELS[0]]["tools"]["lyren"]
    return [f"![{headline(hosts)}]({PICTURE})", "",
            f"[Lyren](benches/clbg-kernels/lyren/) at {lyren_link(revision)}, measured on shared "
            "CI runners. These numbers are directional and not a result under "
            "[METHODOLOGY.md](METHODOLOGY.md). Raw samples: [`results/lyren/`](results/lyren/).", ""]


def comment(root: pathlib.Path, base: str, run: str, owner: str) -> str:
    """The comment on the measured commit. base is the URL of the files of the commit that
    holds the receipts, so that the picture stays the one of this run."""
    hosts = load(root)
    first = hosts[HOSTS[0]][KERNELS[0]]
    # The names of the two programs beside C in the header and in the receipts.
    programs = [(name, label) for label, name, _ in SERIES]
    out = ["> [!NOTE]",
           f"> 🤖 **GitHub Actions responding on behalf of {owner}**", "",
           f"Generated automatically by this [`lyren.yml` run]({run}). Every number comes "
           "from its receipts.", "",
           f"### {headline(hosts)}", "",
           f"Directional: shared runners, no lock. Lyren {lyren_link(first['tools']['lyren'])}, "
           f"{first['runs']} runs, medians of whole processes.", "",
           f"![{headline(hosts)}]({base}/{PICTURE})"]
    header = ["Kernel", *(f"{name} (ms)" for name, _ in programs), "C (ms)",
              *(f"C ÷ {name}" for name, _ in programs)]
    for host in HOSTS:
        docs = hosts[host]
        tools = docs[KERNELS[0]]["tools"]
        out += ["", f"#### {system_name(docs[KERNELS[0]])}", "",
                f"{tools['cpu']} · {tools['clang']}", "",
                "| " + " | ".join(header) + " |",
                "| --- |" + " ---: |" * (len(header) - 1)]
        for kernel in KERNELS:
            doc = docs[kernel]
            cells = [kernel, *(f"{median(doc, label):,.1f}" for _, label in programs),
                     f"{median(doc, 'c'):,.1f}",
                     *(times(ratio(doc, label)) for _, label in programs)]
            out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=pathlib.Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="fail if the chart is stale")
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
    chart = draw(load(opts.root))
    path = opts.root / CHART
    if opts.check:
        if not path.is_file() or path.read_text() != chart:
            print(f"{CHART} is stale: run python3 harness/gen_lyren.py", file=sys.stderr)
            return 1
        if not (opts.root / PICTURE).is_file():
            print(f"{PICTURE} is missing: run nix run .#render -- {CHART} {PICTURE}",
                  file=sys.stderr)
            return 1
        print(f"OK: {CHART} matches results/lyren/.")
        return 0
    path.write_text(chart)
    print(f"wrote {CHART}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
