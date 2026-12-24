---
name: github-workflows
description: Create, review, fix and maintain GitHub Actions workflows that stay runnable without GitHub. Logic lives in script files behind Makefile targets, not inline in YAML, with linting, tests, least privilege and pinned actions. Built on software-craftsmanship. Use whenever the work touches .github/workflows, action.yml, composite or reusable workflows, or for requests like "add a CI job", "automate this release", "why did the workflow fail", "run this locally" or "harden this pipeline", even if the user never says "GitHub Actions".
metadata:
  short_description: "Write GitHub Actions workflows you can also run without GitHub."
  category: "Platform"
---

# GitHub workflows

A workflow decides **when and where** something runs. A script decides **what**
runs. Keep that line, and anyone can do the job from a laptop when GitHub, a
runner or an action is unavailable.

Foundation: `software-craftsmanship` (simple design, TDD, small single-purpose
units, honest reporting). Load it alongside this skill. Use `go-development` or
`python-development` for helpers written in those languages. Where a repo has
its own conventions, the repo wins.

## The rule: no inline scripts

A `run:` step is **one command** that calls a Makefile target or a script file.

```yaml
# Good
- run: make test

# Avoid: logic that exists only inside GitHub
- run: |
    for chart in charts/*/; do
      helm lint --strict "$chart"
    done
```

Why this matters:

- **No dependency on GitHub.** Logic in YAML can only be run by GitHub, or by
  an emulator of it. A script runs anywhere, including during an outage or an
  urgent manual release.
- **Ordinary standards apply.** A file gets shellcheck, formatting, tests, code
  review and reuse like any other code.
- **One definition.** CI and people run the same target, so they cannot drift.

`actionlint` also runs shellcheck over inline `run:` blocks, and `act` can run
many workflows locally. Both are useful, and neither replaces this rule:
`actionlint` only lints, and `act` needs Docker and does not reproduce all of
GitHub. See `references/inline-scripts.md` for the evidence and the exceptions.

Check a repo with `scripts/check_inline_run.py` (in this skill):

```bash
uv run scripts/check_inline_run.py path/to/repo
```

## Layering

| Layer | Holds | Does not hold |
|---|---|---|
| Workflow YAML | triggers, permissions, concurrency, runner, tool setup, secrets passed as `env` | logic, loops, conditionals on data |
| `Makefile` | the task names people type, and their order | more than a line or two of shell per target |
| `scripts/` | the logic, one job per file | anything that assumes GitHub exists |

## Writing the scripts

- Start bash with `#!/usr/bin/env bash` and `set -euo pipefail`; add a header
  comment saying what it does, its inputs and whether it changes anything.
- Take input from arguments or environment variables with names of your own.
  Map GitHub's values in the YAML (`env: VERSION: ${{ github.ref_name }}`).
- Make `GITHUB_OUTPUT`, `GITHUB_STEP_SUMMARY` and other runner files optional:
  `>>"${GITHUB_OUTPUT:-/dev/stdout}"`.
- Anything that publishes, deletes or deploys defaults to a dry run, or needs
  an explicit variable, so running it locally is safe.
- Be idempotent, so a re-run is safe.
- Move to Python or Go when bash needs data structures or real error handling.

## Writing the Makefile

- A bare `make` should be safe and useful. Give each CI job one target.
- Check for required tools first and say how to install a missing one.
- Pin tool versions in one file (such as `mise.toml`) that both CI and people
  use.
- Where a tool cannot be installed, document the manual or containerised path.
  Never let a missing tool look like a passing check.

## Writing the workflow

- `permissions:` at the top, `contents: read` by default; widen per job.
- Set `timeout-minutes` on every job, and `concurrency` wherever two runs
  could collide. Do not cancel a deployment midway.
- Pin third-party actions to a full commit SHA with the version in a comment,
  or use GitHub's dependency lockfile (`gh actions-lock`) if the repo has
  adopted it. See `references/security.md`.
- Never put `${{ }}` of untrusted data in a `run:` line. Pass it through `env:`
  and quote it in the script.
- Prefer few actions. An action that wraps one CLI command is a `make` target.
- Add `workflow_dispatch` to anything you may need to start by hand.

## Procedure

1. **Read** the existing workflows, Makefile and scripts. Follow their names.
2. **Test first** for script logic: a failing test or fixture, then the code.
3. **Write** the script, then the Makefile target, then the workflow step.
4. **Run it locally** through the same target CI uses.
5. **Check:** `shellcheck` on scripts, `actionlint` on workflows,
   `check_inline_run.py`, and `zizmor` if available.
6. **Report** what ran and what did not. A workflow is unproven until it has
   run on GitHub; say so.

**Changing an existing repo:** move one inline block at a time into a script,
keeping behaviour identical. Note the default shell: unset is `bash -e`, while
`shell: bash` adds `-o pipefail`, so adding `pipefail` in the script can turn a
quietly failing pipe into a failure. Say so when it might.

## Starting point

`assets/skeleton/` has a workflow, Makefile and script that work together. Copy
it, then rename the targets to the repo's tasks.

## Reference files

| File | Read when |
|---|---|
| `references/inline-scripts.md` | deciding whether an exception is justified, or asked why not inline |
| `references/security.md` | setting permissions, pinning actions, handling untrusted input |

_Created using Anthropic Claude._
