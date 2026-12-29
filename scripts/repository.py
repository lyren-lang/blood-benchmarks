"""Compare or apply the pull request settings for this repository."""

import argparse
import difflib
import json
import subprocess
import sys
from pathlib import Path

CONFIG = Path(__file__).resolve().parents[1] / ".github" / "repository.json"
FIELDS = {
    "has_pull_requests",
    "pull_request_creation_policy",
    "allow_merge_commit",
    "allow_squash_merge",
    "allow_rebase_merge",
}


# REST omits the merge methods for readers. GraphQL exposes all five settings.
QUERY = """
query($owner: String!, $name: String!) {
  repository(owner: $owner, name: $name) {
    id: databaseId
    full_name: nameWithOwner
    admin: viewerCanAdminister
    has_pull_requests: hasPullRequestsEnabled
    pull_request_creation_policy: pullRequestCreationPolicy
    allow_merge_commit: mergeCommitAllowed
    allow_squash_merge: squashMergeAllowed
    allow_rebase_merge: rebaseMergeAllowed
  }
}
"""


def api(repo, changes=None):
    command = ["gh", "api", "--hostname", "github.com"]
    if changes is None:
        owner, name = repo.split("/")
        command += [
            "graphql",
            "-f",
            f"query={QUERY}",
            "-f",
            f"owner={owner}",
            "-f",
            f"name={name}",
        ]
        data = json.loads(subprocess.check_output(command))["data"]["repository"]
        policy = data["pull_request_creation_policy"]
        data["pull_request_creation_policy"] = policy.lower()
        return data
    command += [f"repos/{repo}", "--method", "PATCH", "--input", "-"]
    return json.loads(
        subprocess.check_output(command, input=json.dumps(changes).encode())
    )


def settings(data, config):
    if data["id"] != config["id"] or data["full_name"] != config["repository"]:
        raise ValueError(
            "Repository name or ID changed. Check the transfer before applying."
        )
    if not FIELDS.issubset(data):
        raise ValueError(
            "GitHub withheld pull request settings. Check repository access."
        )
    return {key: data[key] for key in FIELDS}


def lines(values):
    return (json.dumps(values, indent=2, sort_keys=True) + "\n").splitlines(
        keepends=True
    )


def reconcile(config, apply):
    repo = config["repository"]
    wanted = config["settings"]
    if set(wanted) != FIELDS:
        raise ValueError("Expected exactly the five pull request settings.")
    data = api(repo)
    live = settings(data, config)
    if live == wanted:
        print(f"{repo} matches .github/repository.json")
        return 0
    sys.stdout.writelines(
        difflib.unified_diff(
            lines(live), lines(wanted), repo, ".github/repository.json"
        )
    )
    if not apply:
        return 1
    if not data["admin"]:
        raise ValueError(f"Admin access to {repo} is required to apply these settings.")
    if settings(api(repo, wanted), config) != wanted:
        raise ValueError(f"GitHub did not apply all settings to {repo}.")
    print(f"Updated {repo}")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("diff", "apply"))
    args = parser.parse_args()
    try:
        return reconcile(json.loads(CONFIG.read_text()), args.action == "apply")
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
