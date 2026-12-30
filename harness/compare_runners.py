"""Compare two Blacksmith sizes only after validating each complete set of samples."""

import json
import os
import re
import sys
from pathlib import Path

from lyren_results import SYSTEMS, receipts
from validate_receipts import load_strict


def pairs(standard, compact):
    identity = (
        "kernel",
        "suite",
        "program",
        "n",
        "args",
        "controls",
        "reference",
        "scope",
        "variants",
        "manifest_sha256",
        "source_sha256",
        "driver_sha256",
        "clbg_driver_sha256",
        "reference_sha256",
        "stdout_sha256",
        "stdout_bytes",
        "timer",
        "order",
        "blood_cpu",
        "blood_jobs",
        "thin",
        "warmup",
        "max_runs",
        "budget_s",
    )
    tools = (
        "lyren",
        "candidate",
        "baseline",
        "baseline_ports",
        "current",
        "blood_source",
        "python",
        "clang",
        "sdk",
        "rustc",
        "go",
    )
    if (
        any(standard.get(k) != compact.get(k) for k in identity)
        or any(standard["tools"].get(k) != compact["tools"].get(k) for k in tools)
        or standard["programs"].keys() != compact["programs"].keys()
        or any(
            program["flags"] != compact["programs"][label]["flags"]
            for label, program in standard["programs"].items()
        )
    ):
        raise ValueError("Different workloads, outputs or compiler versions")
    for label in ("lyren", "lyren-candidate", "lyren-tuned", "lyren-simd",
                  "lyren-candidate-tuned", "lyren-candidate-simd"):
        if label not in standard["programs"]:
            continue
        left, right = (doc["summary"][label] for doc in (standard, compact))
        change = right["median_ms"] / left["median_ms"] - 1
        same = (
            standard["programs"][label]["sha256"]
            == compact["programs"][label]["sha256"]
        )
        cells = [f"{s['median_ms']:.3f} ± {s['mad_ms']:.3f}" for s in (left, right)]
        rounds = f"{standard['runs']} / {compact['runs']}"
        yield [label, *cells, f"{change:+.1%}", rounds, "same" if same else "different"]


def machines(a, b):
    labels = [
        re.fullmatch(r"blacksmith-([0-9]+)vcpu-(.+)", d["runner"]) for d in (a, b)
    ]
    if (
        not all(labels)
        or labels[0][2] != labels[1][2]
        or int(labels[0][1]) <= int(labels[1][1])
    ):
        raise ValueError("Expected the standard and compact runners on the same OS")
    return tuple(
        f"{d['runner']} · {d['tools']['cpu']} · {d['logical_cpus']} visible CPUs"
        for d in (a, b)
    )


def compare(root, pins):
    roots = (root / "standard", root / "compact")
    for folder in roots:
        receipts(folder, pins, comparing=True)
    yield "## Blacksmith runner comparison"
    yield ""
    yield (
        f"Source `{pins['source']}`. Median ± MAD in ms. Change is compact time "
        "relative to standard time. A positive value means slower. CPU models, "
        "builds and host load can vary. This does not isolate the effect of core count."
    )
    for host in SYSTEMS:
        directories = [folder / "results/lyren" / host for folder in roots]
        files = [{p.relative_to(d) for p in d.rglob("*.json")} for d in directories]
        if files[0] != files[1]:
            raise ValueError(f"{host}: different receipt sets")
        yield f"\n### {host}\n"
        grouped = {}
        for path in sorted(files[0]):
            a, b = (load_strict(d / path) for d in directories)
            rows = grouped.setdefault(machines(a, b), [])
            for cells in pairs(a, b):
                rows.append("| " + " | ".join([path.stem, *cells]) + " |")
        for (standard, compact), rows in grouped.items():
            yield f"Standard {standard} · Compact {compact}\n"
            yield "| Workload | Compiler | Standard | Compact | Change | Runs (std / compact) | Binary |"
            yield "|---|---|---:|---:|---:|---:|---|"
            yield from rows
            yield ""


if __name__ == "__main__":
    print("\n".join(compare(Path(sys.argv[1]), json.loads(os.environ["PINS"]))))
