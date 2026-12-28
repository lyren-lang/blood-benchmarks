"""Print the newest commit of Lyren's main whose checks passed, or the pinned one.

    python3 latest_lyren.py PINNED_COMMIT

A commit counts if each of CHECKS ran on it and every run of that name succeeded. Only
commits after the pinned one are considered, so that the pin never goes back. Uses gh.
"""

import json
import re
import subprocess
import sys


REPOSITORY = "ubugeeei-prod/lyren"
CHECKS = ("check", "bootstrap", "native")


def api(path):
    run = subprocess.run(["gh", "api", f"repos/{REPOSITORY}/{path}"], check=True,
                         stdout=subprocess.PIPE, timeout=60)
    return json.loads(run.stdout)


def passed(runs):
    for name in CHECKS:
        found = [run["conclusion"] for run in runs
                 if run["name"] == name and run["app"]["slug"] == "github-actions"]
        if not found or set(found) != {"success"}:
            return False
    return True


def latest(pinned):
    state = api(f"compare/{pinned}...main?per_page=1")["status"]
    if state != "ahead":
        if state != "identical":
            print(f"::warning::main is {state} of the pinned Lyren; the pin stays",
                  file=sys.stderr)
        return pinned
    for commit in api("commits?sha=main&per_page=100"):
        sha = commit["sha"]
        if sha == pinned:
            break
        if not re.fullmatch(r"[0-9a-f]{40,64}", sha):
            raise ValueError(f"no commit id: {sha!r}")
        if passed(api(f"commits/{sha}/check-runs?per_page=100")["check_runs"]):
            return sha
    return pinned


if __name__ == "__main__":
    try:
        print(latest(sys.argv[1]))
    except (KeyError, OSError, ValueError, subprocess.SubprocessError) as error:
        sys.exit(f"cannot find the latest Lyren: {error!r}")
