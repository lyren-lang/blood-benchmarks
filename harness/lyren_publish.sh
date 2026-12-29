#!/usr/bin/env bash
# Publish a complete report with an independent index. No source branch is checked out here.
set -euo pipefail

directory=$(realpath "$1")
previous=$2
source=$(jq -er .source "$directory/pins.json")
[[ $source == "$(git rev-parse HEAD)" ]]
python3 -B harness/lyren_results.py "$directory" --check >&2

refs=$(git ls-remote origin refs/heads/main refs/heads/benchmarks)
if [[ $(awk '$2 == "refs/heads/main" {print $1}' <<< "$refs") != "$source" ||
      $(awk '$2 == "refs/heads/benchmarks" {print $1}' <<< "$refs") != "$previous" ]]; then
  echo "The sources or the published measurements changed during the run." >&2
  exit 0
fi

parent=()
if [[ -n $previous ]]; then
  git fetch --no-tags --quiet --depth=1 origin refs/heads/benchmarks
  [[ $(git rev-parse FETCH_HEAD) == "$previous" ]] || exit 0
  parent=(-p "$previous")
  newer=$(git show "$previous:pins.json" | jq --slurpfile now "$directory/pins.json" '
    [.run, .attempt] < [$now[0].run, $now[0].attempt]')
  if [[ $newer != true ]]; then
    echo "The published run is at least as recent." >&2
    exit 0
  fi
fi

scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
gitdir=$(git rev-parse --absolute-git-dir)
tree=$(
  set -e
  export GIT_INDEX_FILE="$scratch/index"
  cd "$directory"
  export GIT_DIR="$gitdir" GIT_WORK_TREE="$directory"
  git read-tree --empty
  # A global ignore for /site must not drop either of the two checked charts.
  git -c core.excludesFile=/dev/null add -- README.md index.html pins.json version.json results/lyren \
    site/charts/00-lyren-rivals.svg site/charts/00-lyren-rivals.png
  git write-tree
)
lyren=$(jq -er '.measured.lyren[:9]' "$directory/pins.json")
run=$(jq -er .run "$directory/pins.json")
commit=$(git commit-tree "$tree" "${parent[@]}" \
  -m "docs(benchmarks): measure Lyren $lyren in run $run" \
  -m "Source commit: $source")
git push --quiet origin "$commit:refs/heads/benchmarks" >&2
echo "$commit"
