"""Carry the last successful compiler pins between runs without editing main."""

import argparse
import json
from pathlib import Path
import re
import subprocess

from lyren_ports import latest_blood, latest_lyren


def defaults(root):
    url = json.loads((root / "flake.lock").read_text())["nodes"]["lyren"]["locked"]["url"]
    return {"lyren": url.split("/")[-1].removesuffix(".tar.gz"),
            "blood": json.loads((root / "benches/clbg-kernels/lyren/blood.json").read_text())}


def validate(pins, *, require_source=True):
    if not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", pins["lyren"]):
        raise ValueError("invalid Lyren revision")
    blood = pins["blood"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", blood["version"]):
        raise ValueError("invalid Blood release")
    if set(blood["sha256"]) != set(latest_blood.PLATFORMS) or not all(
            re.fullmatch(r"[0-9a-f]{64}", sha) for sha in blood["sha256"].values()):
        raise ValueError("missing or invalid Blood archive digest")
    if require_source or "source" in blood:
        source = blood.get("source", {})
        if (not re.fullmatch(r"[0-9a-f]{40}", source.get("rev", ""))
                or not re.fullmatch(r"sha256-[A-Za-z0-9+/]{43}=", source.get("hash", ""))):
            raise ValueError("invalid Blood package source")


def select(current, previous):
    """An explicit pin change on main takes precedence for that compiler alone."""
    chosen = dict(current)
    if previous:
        for key in chosen:
            if current[key] == previous["defaults"][key]:
                chosen[key] = previous["measured"][key]
    validate(chosen)
    return chosen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--follow", action="store_true")
    parser.add_argument("--source", required=True)
    parser.add_argument("--run", type=int, required=True)
    parser.add_argument("--attempt", type=int, required=True)
    args = parser.parse_args()
    previous = json.loads(args.previous.read_text()) if args.previous else {}
    current = defaults(Path.cwd())
    chosen = select(current, previous)
    if args.follow:
        release = subprocess.run(["gh", "api", "repos/anomalyco/blood/releases/latest"],
                                 stdout=subprocess.PIPE, timeout=60, check=True)
        chosen["blood"] = latest_blood.pin(json.loads(release.stdout), chosen["blood"])
        chosen["lyren"] = latest_lyren.latest(chosen["lyren"])
        validate(chosen)
    changed = previous.get("measured") != chosen or previous.get("source") != args.source
    report = dict(source=args.source, run=args.run, attempt=args.attempt,
                  defaults=current, measured=chosen)
    print(f"changed={json.dumps(changed)}")
    print("pins=" + json.dumps(report, separators=(",", ":")))


if __name__ == "__main__":
    main()
