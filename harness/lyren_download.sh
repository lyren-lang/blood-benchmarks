#!/usr/bin/env bash
set -euo pipefail

root=$1
for group in clbg compile-bvr41 hash-csv-float toml-image; do
  gh run download "$GITHUB_RUN_ID" -R "$GITHUB_REPOSITORY" -n "lyren-ubuntu-24.04-$group" \
    -D "$root/results/lyren/linux-x86_64"
  gh run download "$GITHUB_RUN_ID" -R "$GITHUB_REPOSITORY" -n "lyren-macos-26-$group" \
    -D "$root/results/lyren/macos-arm64"
done
