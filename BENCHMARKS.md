# Cloud benchmarks

Run development measurements on Blacksmith through GitHub Actions. Each pull request
gets its own jobs. To compare a worktree before opening a pull request, push its branch
and run the workflow on that branch. Only files in the pushed commit reach the runner.
Keep each experiment on a separate branch. Never send private inputs or credentials.

```sh
branch=$(git branch --show-current)
gh workflow run lyren.yml --repo ubugeeei-prod/blood-benchmarks --ref "$branch"
gh run list --repo ubugeeei-prod/blood-benchmarks --workflow lyren.yml --branch "$branch"
```

Add `-f candidate=COMMIT` to time a second Lyren compiler beside the pinned one.
For the two-size comparison, add `-f compare_runners=true`. Both options can be used
together. Candidate, pull request, non-main branch and size comparison runs leave
the published measurements untouched. Normal runs of the pinned tools on `main`
publish only after verification succeeds.

| Platform | Standard | Extra runner in the comparison |
| --- | --- | --- |
| Linux x86-64, Ubuntu 24.04 | 32 vCPUs | 8 vCPUs |
| macOS 15, Apple silicon | 12 vCPUs | 6 vCPUs |

Read **Compare** in the workflow summary. The percentage is
`100 × (compact median / standard median − 1)`. Positive values mean the compact
runner took longer. Each row gives the median and median absolute deviation in
milliseconds. The summary flags differing binary hashes. The raw reports record the
runner label, CPU model and number of visible logical CPUs. CPU generation, host load
and binaries can also change, so the comparison cannot attribute a difference solely
to core count. Compare languages within one job. Repeat the same commit before
drawing conclusions from small differences.

```sh
gh run download RUN_ID --repo ubugeeei-prod/blood-benchmarks --pattern 'lyren-*' --dir .work/run-RUN_ID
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
gh workflow run lyren.yml --ref "$(git branch --show-current)" \
  -f trial=compile-time -f previous_ports="$(git rev-parse origin/main)" -f runs=10
```

Use `clbg` for the five strict ports, `tuned` or `simd` for the separate experiments,
or a suite name such as `image`. Each trial runs on the two standard runners and
keeps its results in the workflow artefacts. It cannot publish or compare runner
sizes. Omitting `previous_ports` keeps the usual comparisons for that suite.

## Blacksmith account

GitHub Actions uses the organisation's runner integration. It needs no personal
Blacksmith credentials. To inspect the runner catalogue, use the pinned CLI from
either checkout. Sign in once for both repositories and all their worktrees.

```sh
nix run .#blacksmith -- auth login --organization ubugeeei-prod --non-interactive
nix run .#blacksmith -- auth status
nix run .#blacksmith -- runners catalog --format table
```

The CLI uses `$XDG_STATE_HOME/ubugeeei-prod/.blacksmith`, falling back to
`~/.local/state/ubugeeei-prod/.blacksmith` when the state path is absent or relative.
The directory is private to its owner. The wrapper keeps the usual home directory
for Git so that global ignore rules still apply. It never falls back to another
organisation's login.

### Test a worktree before pushing

For an unpublished change, use a clean checkout containing only the intended files.
A Testbox mirrors that checkout, including local changes. Keep credentials, private
inputs and unrelated work outside it. Start one session per worktree and platform.

```sh
nix run .#blacksmith -- testbox warmup lyren-testbox.yml --ref main --idle-timeout 10
nix run .#blacksmith -- testbox run --id "$id" 'nix run .#verify'
nix run .#blacksmith -- testbox stop --id "$id"
```

Set `id` to the session returned by warmup. Use `lyren-testbox-macos.yml` for
Apple silicon. Both workflows are manual and read-only. They install Nix, and
leave the command and the collection of results to the caller. Stop the session
after downloading its results. These measurements do not replace published runs.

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
