"""Build a standalone report from one complete Lyren benchmark run."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from statistics import median
import tomllib

import gen_lyren as chart
from validate_receipts import load_strict, _reject_constant
from lyren_pins import validate

TEMPLATE = Path(__file__).with_name("lyren_report.html")
PRIVATE = re.compile(Path(__file__).with_name("private-metadata.txt").read_text().strip())
SYSTEMS = {"linux-x86_64": ("Linux", "x86_64"), "macos-arm64": ("Darwin", "arm64")}
HOSTED = {"linux-x86_64": "ubuntu-24.04", "macos-arm64": "macos-15"}
MANIFEST = chart.ROOT / "benches/clbg-kernels/bench.toml"
CLBG = {row["name"]: row for row in tomllib.loads(MANIFEST.read_text())["kernel"]}
# Requiring the same files on both hosts alone would accept a missing job on both.
CASES = {"compile-time": 4, "smhasher3-hash": 4, "csv": 5, "bvr41": 8,
         "float-url": 1, "image": 2, "toml": 4}
NAMES = {"lyren": "Lyren", **{key: name for key, name, _ in chart.TABLE_RIVALS},
         chart.BASELINE: "Baseline"}


def check_public(path, text):
    if PRIVATE.search(text):
        raise ValueError(f"{path.name}: private metadata")


def public_record(path, record):
    check_public(path, json.dumps(record, ensure_ascii=False))
    source = record.get("source")
    if isinstance(source, dict) and str(source.get("visibility", "")).strip().lower().startswith("private"):
        raise ValueError(f"{path.name}: private record")
    return record


def check_samples(path, doc):
    labels = list(doc["programs"])
    runs = doc["runs"]
    warmup = doc["warmup"]
    if (runs < 1 or warmup < 0 or set(labels) != set(doc["summary"])
            or "lyren" not in labels or len(labels) < 2):
        raise ValueError(f"{path}: inconsistent program list or round count")
    samples = (public_record(path, json.loads(line, parse_constant=_reject_constant))
               for line in path.read_text().splitlines())
    times = {key: [] for key in labels}
    for i in range(-warmup, runs):
        for label in labels if i % 2 == 0 else reversed(labels):
            row = next(samples, None)
            if (not row or row["round"] != i or row["implementation"] != label
                    or row["warmup"] != (i < 0) or row["stdout_sha256"] != doc["stdout_sha256"]
                    or type(row["wall_ns"]) is not int or row["wall_ns"] <= 0):
                raise ValueError(f"{path}: wrong sample for {label} in round {i}")
            if i >= 0:
                times[label].append(row["wall_ns"] / 1e6)
    if list(samples):
        raise ValueError(f"{path}: unexpected samples")
    for label, values in times.items():
        mid = median(values)
        deviations = median(abs(t - mid) for t in values)
        calculated = dict(median_ms=mid, mad_ms=deviations,
                          minimum_ms=min(values), maximum_ms=max(values))
        if any(doc["summary"][label][key] != value for key, value in calculated.items()):
            raise ValueError(f"{path}: {label} summary differs from the samples")


def check_families(doc):
    name = doc["kernel"]
    row = CLBG.get(name)
    if (not row or doc["scope"] != row["tier"] or doc["n"] != row["n"]
            or doc["stdout_sha256"] != row["stdout_sha256"]):
        raise ValueError(f"{name}: wrong CLBG workload, tier or output")
    expected = {"lyren-" + family for family, kernels in chart.EXPERIMENTS.items()
                if "variants" in doc and name in kernels}
    release = chart.blood_of(doc["tools"]).split()[1]
    required = {"c", f"blood-{release}", "lyren", *expected}
    if "candidate" in doc["tools"]:
        required.add("lyren-candidate")
        required.update(k.replace("lyren-", "lyren-candidate-") for k in expected)
    variants = doc.get("variants", {})
    if set(doc["programs"]) - {chart.BASELINE} != required or set(variants) != expected:
        raise ValueError(f"{name}: inconsistent CLBG families")
    for label, meta in variants.items():
        family = label.removeprefix("lyren-")
        entry = "spectral_norm_simd" if (name, family) == ("spectral-norm", "simd") else name.replace("-", "_")
        paths = {f"variants/{entry}.lyr", "variants/cli.lyr"}
        if name in ("nbody", "spectral-norm"):
            paths.add("variants/decimal.lyr")
        hashes = meta.get("source_sha256", {})
        if (meta.get("scope") != f"experimental-{family}" or set(hashes) != paths
                or any(not re.fullmatch("[0-9a-f]{64}", sha) for sha in hashes.values())
                or hashes[f"variants/{entry}.lyr"] == doc["source_sha256"][name.replace("-", "_") + ".lyr"]):
            raise ValueError(f"{name}: inconsistent {family} source or scope")


def receipts(root, pins, *, require_hosted=False):
    base = root / "results" / "lyren"
    seen = set()
    baselines = set()
    runners = {}
    editions = set()
    for host, system in SYSTEMS.items():
        found = Counter()
        kernels = set()
        for path in sorted((base / host).rglob("*.json")):
            doc = public_record(path, load_strict(path))
            tools = doc["tools"]
            if "candidate" in tools or "lyren-candidate" in doc["programs"]:
                raise ValueError(f"{path}: unexpected candidate compiler")
            label = doc.get("runner")
            cpus = doc.get("logical_cpus")
            if (runners.setdefault(host, label) != label
                    or (label is not None and (type(cpus) is not int or cpus < 1))):
                raise ValueError(f"{path}: inconsistent runner metadata")
            if (doc["mode"] != "bench" or doc["locked"] is not False
                    or doc["publishable"] is not False or (doc["system"], doc["machine"]) != system
                    or tools["lyren"] != pins["measured"]["lyren"]
                    or chart.blood_of(tools).split()[1] != pins["measured"]["blood"]["version"]):
                raise ValueError(f"{path}: unexpected host, mode or compiler")
            if path.parent == base / host / "ports":
                rev = pins["measured"]["blood"].get("source", {}).get("rev")
                if doc["suite"] == "image" and tools.get("blood_source") != rev:
                    raise ValueError(f"{path}: wrong source for the Blood image package")
                if path.stem != f"{doc['suite']}-{doc['program']}":
                    raise ValueError(f"{path}: unexpected port")
                found[doc["suite"]] += 1
            elif path.parent == base / host and path.stem == doc.get("kernel"):
                check_families(doc)
                editions.add("variants" in doc)
                kernels.add(path.stem)
            else:
                raise ValueError(f"{path}: unexpected receipt")
            baselines.add((tools["baseline"], tools["baseline_ports"]))
            log = path.with_suffix(".jsonl")
            check_samples(log, doc)
            seen.update((path, log))
        if kernels != set(chart.KERNELS):
            raise ValueError(f"{host}: expected {chart.KERNELS}, got {sorted(kernels)}")
        if found != CASES:
            raise ValueError(f"{host}: expected {CASES}, got {dict(found)}")
    if len(editions) != 1:
        raise ValueError("the jobs measured different CLBG families")
    if len(baselines) != 1:
        raise ValueError("the jobs used different baselines")
    # Pages may rebuild an older snapshot. Never mix it with a hosted run.
    if (require_hosted or any(label in HOSTED.values() for label in runners.values())) and runners != HOSTED:
        raise ValueError("unexpected runner for this platform")
    if {path for path in base.rglob("*") if path.is_file()} != seen:
        raise ValueError(f"{base}: unexpected files")
    return baselines.pop()


def workload(host, suite, name, doc):
    kernel = suite == chart.KERNEL_SUITE
    filename = name if kernel else f"ports/{suite}-{name}"
    group = chart.group_name(suite, doc)
    notes = chart.differs(group, name)
    values = []
    for key in NAMES:
        if key not in doc["summary"]:
            continue
        summary = doc["summary"][key]
        kind = {chart.BASELINE: "baseline", "lyren": "lyren", "blood": "blood"}.get(key, "other")
        ratio = None
        if key != "lyren":
            ratio = ("≈ " if chart.noise(doc, key) else "") + chart.times(chart.ratio(doc, key))
        values.append(dict(name=NAMES[key], kind=kind, ms=summary["median_ms"],
                           mad=summary["mad_ms"], instructions=summary.get("instructions"),
                           note=notes.get(key), ratio=ratio))
    if set(doc["summary"]) - NAMES.keys():
        raise ValueError(f"{filename}: a comparison is missing from the report")
    scope = doc["scope"] + (f" · N = {doc['n']:,}" if kernel else "")
    cpu = doc["tools"]["cpu"]
    if doc.get("runner"):
        cpu += f" · {doc['runner']} · {doc['logical_cpus']} visible CPUs"
    return dict(group=group, experiment=group != suite, name=name, scope=scope,
                runs=doc["runs"], warmups=doc["warmup"],
                cpu=cpu, values=values, note=chart.compilers([doc]),
                raw=f"results/lyren/{host}/{filename}.json")


def website(root, pins, baseline):
    hosts = chart.load(root)
    ports = chart.load_ports(root, hosts)
    reports = {}
    for host in chart.HOSTS:
        rows, start = [], []
        for _, group in chart.row_groups(hosts[host], ports[host]):
            for suite, name, _, doc in group:
                rows.append(workload(host, suite, name, doc))
                start.append(datetime.fromisoformat(doc["started"]).astimezone(timezone.utc))
        reports[host.split("-")[0]] = dict(rows=rows, date=min(start).strftime("%d %b %Y %H:%M UTC"))
    data = dict(section="suites", repo=chart.REPOSITORY, compiler=pins["measured"]["lyren"],
                blood=pins["measured"]["blood"]["version"], source=pins["source"],
                reproduction=pins.get("reproduction"), baseline=baseline, reports=reports,
                run=pins["run"])
    template = TEMPLATE.read_text().replace("@@REPO@@", chart.REPOSITORY)
    version = sha256((template + json.dumps(data, sort_keys=True)).encode()).hexdigest()
    payload = json.dumps(dict(data, snapshot=version), separators=(",", ":"), allow_nan=False)
    page = template.replace("@@DATA@@", payload.replace("<", "\\u003c"))
    return {"index.html": page, "version.json": json.dumps({"snapshot": version}) + "\n"}


def generate(root, *, require_hosted=False):
    path = root / "pins.json"
    pins = public_record(path, load_strict(path))
    source = pins["source"]
    revision = pins.get("reproduction", source)
    # The first published run predates the separate image source pin.
    for key in ("defaults", "measured"):
        validate(pins[key], require_source=revision == source)
    if (not all(re.fullmatch("[0-9a-f]{40}", sha) for sha in (source, revision))
            or type(pins["run"]) is not int
            or pins["run"] <= 0 or type(pins["attempt"]) is not int or pins["attempt"] <= 0):
        raise ValueError("invalid source or run")
    baseline, _ = receipts(root, pins, require_hosted=require_hosted)
    run = f"{chart.REPOSITORY}/actions/runs/{pins['run']}"
    link = f"[Source]({chart.REPOSITORY}/tree/{source})"
    if revision != source:
        link = (f"Measured at `{source[:9]}` · "
                f"[Reproduce with `{revision[:9]}`]({chart.REPOSITORY}/tree/{revision})")
    intro = [f"# {chart.TITLE}", "", f"[Interactive report]({chart.REPORT}) · "
             f"[Workflow run]({run}) · [Compiler pins](pins.json) · "
             f"[Receipts and samples](results/lyren/) · {link}", ""]
    readme = chart.report(root, chart.picture(chart.CHART), intro)
    return {chart.CHART: chart.charts(root), "README.md": readme,
            **website(root, pins, baseline)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--require-hosted", action="store_true",
                        help="require current GitHub runner labels for new measurements")
    args = parser.parse_args()
    root = args.directory.resolve()
    if (root / ".git").exists() or root == chart.ROOT:
        parser.error("use a separate directory for the published files")
    if any(p.is_symlink() for p in root.rglob("*")):
        parser.error("only regular files may be published")
    generated = generate(root, require_hosted=args.require_hosted)
    for name, content in generated.items():
        path = root / name
        if args.check:
            if path.read_bytes() != content.encode():
                sys.exit(f"{name} does not match the measurements")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
    if args.check:
        png = root / chart.picture(chart.CHART)
        if not png.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
            parser.error("missing PNG rendition of the chart")
        allowed = {*generated, "pins.json", chart.picture(chart.CHART)}
        for f in root.rglob("*"):
            if f.is_file() and f != png:
                check_public(f, f.read_text())
            if f.is_file() and not f.is_relative_to(root / "results/lyren"):
                if f.relative_to(root).as_posix() not in allowed:
                    parser.error(f"unexpected file {f}")
    print(f"Verified {len(SYSTEMS)} hosts with {len(chart.KERNELS) + sum(CASES.values())} workloads each.")


if __name__ == "__main__":
    main()
