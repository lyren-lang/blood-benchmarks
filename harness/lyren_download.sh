#!/usr/bin/env bash
set -euo pipefail

root=$1
suffix=${2:-}
for group in clbg compile-bvr41 hash-csv-float toml-image; do
  gh run download "$GITHUB_RUN_ID" -n "lyren-ubuntu-24.04-$group$suffix" \
    -D "$root/results/lyren/linux-x86_64"
  gh run download "$GITHUB_RUN_ID" -n "lyren-macos-15-$group$suffix" \
    -D "$root/results/lyren/macos-arm64"
done
