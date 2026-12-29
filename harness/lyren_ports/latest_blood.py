"""Pin the latest release of Blood, if it is not the pinned one.

    gh api repos/anomalyco/blood/releases/latest | python3 latest_blood.py blood.json

Prints true if it wrote the file and false if not. The digests are those that the API gives
for the assets. Nix records the unpacked source hash for the matching image package
before any part of the release is written.
"""

import json
from pathlib import Path
import re
import subprocess
import sys


PLATFORMS = ("linux-x86_64", "macos-arm64")


def matched(pattern, value):
    found = re.fullmatch(pattern, value if isinstance(value, str) else "")
    if not found:
        raise ValueError(f"expected {pattern}, found {value!r}")
    return found[1]


def source_commit(version):
    tag = f"refs/tags/v{version}"
    peeled = tag + "^{}"
    result = subprocess.run(["git", "ls-remote", "--exit-code", "--tags",
                             "https://github.com/anomalyco/blood.git", tag, peeled],
                            capture_output=True, text=True, timeout=60, check=True)
    refs = {name: sha for sha, name in (line.split("\t") for line in result.stdout.splitlines())}
    return matched(r"([0-9a-f]{40})", refs.get(peeled, refs.get(tag)))


def pin(release, current):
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
    rev = source_commit(version)
    source = current.get("source", {})
    if source.get("rev") != rev:
        url = f"https://github.com/anomalyco/blood/archive/{rev}.tar.gz"
        result = subprocess.run(["nix", "store", "prefetch-file", "--name", "source",
                                 "--unpack", "--json", url],
                                stdout=subprocess.PIPE, timeout=360, check=True)
        source = {"rev": rev, "hash": json.loads(result.stdout)["hash"]}
    matched(r"(sha256-[A-Za-z0-9+/]{43}=)", source["hash"])
    return {"version": version, "sha256": digests, "source": source}


def main():
    path = Path(sys.argv[1])
    current = json.loads(path.read_text())
    latest = pin(json.load(sys.stdin), current)
    changed = latest != current
    if changed:
        path.write_text(json.dumps(latest, indent=2) + "\n")
    print(json.dumps(changed))


if __name__ == "__main__":
    try:
        main()
    except (KeyError, OSError, ValueError, subprocess.SubprocessError) as error:
        sys.exit(f"cannot pin the latest release: {error!r}")
