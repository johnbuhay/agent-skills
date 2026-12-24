# Why scripts live in files

Researched 2026-12-24. Tools move quickly; recheck before relying on a detail.

## What newer tools change

| Tool | What it does | What it does not solve |
|---|---|---|
| [actionlint](https://github.com/rhysd/actionlint) | Runs shellcheck on bash and sh `run:` blocks, and pyflakes on Python ones | Lints only. Needs shellcheck installed; skips other shells. The logic still lives in YAML |
| [act](https://github.com/nektos/act) | Runs workflows locally in Docker | Needs Docker. Several features are [unsupported](https://nektosact.com/not_supported.html), including `permissions`, `concurrency`, job environments and OIDC |
| [zizmor](https://docs.zizmor.sh/audits/) | Finds template injection and other risks in workflows | Finds problems; does not make inline logic reusable |
| [Dagger](https://docs.dagger.io) | Pipelines as code that run locally or remotely | A new engine and SDK to adopt. Reasonable for large pipelines, not a reason to inline shell |

So "inline shell cannot be linted" is no longer true. The argument that stands:
logic inside YAML depends on GitHub, or an imitation of it, to run, and cannot
be tested or reused on its own.

## Acceptable exceptions

A `run:` line may stay inline when a file would not help anyone:

- a single command with no logic: `make lint`, `python3 -m pip install -r requirements.txt`
- bootstrapping needed before the repository is checked out

For anything else that must stay inline, mark the line above it so the check
allows it and a reviewer sees why:

```yaml
# inline-ok: runs before checkout
- run: |
    ...
```

## Actions are dependencies too

A marketplace action moves logic out of your repo entirely, which is harder to
run locally than inline shell. For build, test and release steps, prefer a
script that calls the CLI. Keep actions for what only the runner can do:
checkout, tool setup, caching, artifacts, deployment with OIDC.
