# Cloud benchmarks

Run development measurements on GitHub-hosted runners. Each pull request
gets its own jobs. To compare a worktree before opening a pull request, push its branch
and run the workflow on that branch. Only files in the pushed commit reach the runner.
Keep each experiment on a separate branch. Never send private inputs or credentials.

```sh
branch=$(git branch --show-current)
gh workflow run lyren.yml --repo lyren-lang/blood-benchmarks --ref "$branch"
gh run list --repo lyren-lang/blood-benchmarks --workflow lyren.yml --branch "$branch"
```

Add `-f candidate=COMMIT` to time a second Lyren compiler beside the pinned one.
Candidate, single-suite, pull request and non-main branch runs leave the published
measurements untouched. Normal runs of the pinned tools on `main` publish only
after verification succeeds.

The matrix uses `ubuntu-24.04` (Linux x86-64) and `macos-26` (Apple silicon).
Each receipt records its runner label, CPU model and visible logical CPU count.
Compare implementations within one job. Host load, processors and builds can
vary between jobs. Historical receipts retain their original runner labels.
Do not combine measurements across runs, runner types or platforms.

```sh
gh run download RUN_ID --repo lyren-lang/blood-benchmarks --pattern 'lyren-*' --dir .work/run-RUN_ID
```

The standard run splits the suites across four jobs per platform. Every workload
and its rivals stay together. Measurements are directional and follow the
[publication rules](METHODOLOGY.md). The [kernel guide](benches/clbg-kernels/lyren/)
explains pin selection and the separate experimental ports.

## Compare a change to a port

Set `trial` to a single suite and `previous_ports` to the full commit of the
benchmark sources before the edit. The two programs use the same pinned compiler,
inputs and flags, in alternating order on the same runner. A failure to build or
verify either port fails the comparison. The older port is labelled
`lyren-previous` in place of the historical compiler baseline.

```sh
gh workflow run lyren.yml --repo lyren-lang/blood-benchmarks --ref "$(git branch --show-current)" \
  -f trial=compile-time -f previous_ports="$(git rev-parse origin/main)" -f runs=10
```

Use `clbg` for the five strict ports, `tuned` or `simd` for the separate experiments,
or a suite name such as `image`. Each trial runs on the two standard runners and
keeps its results in the workflow artefacts. Trials cannot publish.
Omitting `previous_ports` keeps the usual comparisons for that suite.

## Verify a pushed branch without timing

The read-only smoke workflow builds the pinned tools and checks the strict
`nbody` outputs on both platforms. It uploads no results and cannot publish.

```sh
gh workflow run lyren-smoke.yml --repo lyren-lang/blood-benchmarks --ref "$(git branch --show-current)"
```

## Pull requests

[The repository settings](.github/repository.json) permit pull requests from
collaborators only and enable only **Rebase and merge**. The script checks the
GitHub repository name and immutable ID before changing the five managed fields.
It leaves other settings and branch rules alone. Run from the checkout with
Python 3 and an authenticated GitHub CLI.

```sh
python3 scripts/repository.py diff
python3 scripts/repository.py apply
```

`diff` exits with 0 for a match, 1 for drift and 2 for an error. `apply` needs
repository admin access to change settings. It skips a matching configuration and
verifies GitHub's response after an update.
