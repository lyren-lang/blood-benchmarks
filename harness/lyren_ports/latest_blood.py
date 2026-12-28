"""Pin the latest release of Blood, if it is not the pinned one.

    gh api repos/anomalyco/blood/releases/latest | python3 latest_blood.py blood.json

Prints true if it wrote the file and false if not. The digests are those that the API gives
for the assets, and Nix checks the downloads against them. Anything unexpected in the answer
is an error, so that no part of a release gets pinned.
"""

import json
from pathlib import Path
import re
import sys


PLATFORMS = ("linux-x86_64", "macos-arm64")


def matched(pattern, value):
    found = re.fullmatch(pattern, value if isinstance(value, str) else "")
    if not found:
        raise ValueError(f"expected {pattern}, found {value!r}")
    return found[1]


def pin(release):
    if release["draft"] or release["prerelease"]:
        raise ValueError("the answer is no published release")
    version = matched(r"v([0-9]+\.[0-9]+\.[0-9]+)", release["tag_name"])
    digests = {}
    for platform in PLATFORMS:
        name = f"blood-{version}-{platform}.tar.gz"
        assets = [asset for asset in release["assets"] if asset["name"] == name]
        if len(assets) != 1:
            raise ValueError(f"release {version} has no single asset {name}")
        digests[platform] = matched(r"sha256:([0-9a-f]{64})", assets[0].get("digest"))
    return {"version": version, "sha256": digests}


def main():
    path = Path(sys.argv[1])
    latest = pin(json.load(sys.stdin))
    changed = latest["version"] != json.loads(path.read_text())["version"]
    if changed:
        path.write_text(json.dumps(latest, indent=2) + "\n")
    print(json.dumps(changed))


if __name__ == "__main__":
    try:
        main()
    except (KeyError, OSError, ValueError) as error:
        sys.exit(f"cannot pin the latest release: {error!r}")
