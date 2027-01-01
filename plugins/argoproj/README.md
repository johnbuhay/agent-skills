# argoproj

A Claude Code plugin for developing and operating the [Argo projects](https://github.com/argoproj).

**Status (2026-12-29):** version 0.1.0. Validates and installs. Not yet used against a live cluster, and not reviewed by a person.

## Install

```text
/plugin install argoproj --marketplace johnbuhay/agent-skills
```

Needs Claude Code 2.1.275 or later.

Start a new session afterwards. It adds about 1,400 tokens to every session.

## What is included

| Part | Contents |
|---|---|
| Project skills | `argo-cd`, `argo-workflows`, `argo-events`, `argo-rollouts`, `argo-helm`, `argo-ui`: operations, troubleshooting, authoring, security, upgrades and contributing, in reference files loaded on demand |
| `argo-platform` skill | Which project does what, how they combine, fleet topology |
| Command skills | `/argoproj:diagnose`, `/argoproj:lint`, `/argoproj:upgrade-check` |
| Agents | `argo-operator` (investigate, propose), `argo-developer` (manifests, code) |
| `scripts/argo-triage.py` | Unhealthy objects in a cluster. Runs only `kubectl get`. Needs `kubectl` |
| `scripts/argo-lint.py` | Static checks on Argo manifests. Needs `uv`, or Python with PyYAML |
| `hooks/guard.py` | Asks before commands that delete or change Argo state. A seatbelt, not a security boundary: it does not expand aliases, variables or scripts |

No MCP server is bundled, so the plugin holds no credentials. It acts through the CLIs you already have (`argocd`, `argo`, `kubectl argo rollouts`, `helm`).

## Versions the content was checked against

Argo CD v3.6.7 (also 3.4, 3.5, 3.7.0-rc1), Workflows v4.1.8 and v4.0.17, Events v1.9.14, Rollouts v1.11.0, charts `argo-cd` 10.20.14, `argo-workflows` 2.0.23, `argo-events` 2.5.1, `argo-rollouts` 2.44.2. These go stale: `upgrade-check` looks up current releases.

## How it was checked

- Writers worked from clones of the upstream default branches and release tags.
- `claude plugin validate` passes, and a trial install into an empty config directory loaded every component.
- Relative links resolve. YAML examples parse, except in `argo-rollouts` (not run, see below).
- Annotation names, metric names and CLI flags in the skills were searched for in upstream source and docs.
- The sample Argo Events manifests passed `argo-events lint --strict`, built from the default branch.
- `python3 -m unittest discover -s plugins/argoproj/tests` covers the guard, triage checks and linter (needs `uv`).

## Not verified

- **No live cluster:** no example was applied, no upgrade or migration was exercised, and no PromQL was run. `argo-triage.py` was run only against a fake `kubectl`.
- **Istio and AWS behaviour** (sidecars with workflow and EventBus pods, TLS passthrough, webhook routing, EKS Pod Identity, IAM action lists) is largely general knowledge or inference, not upstream source.
- **Recommendations** such as PromQL thresholds, ring rollouts and regional topology are judgment, not upstream guidance.
- **`argo-ui`:** linking, tests and Storybook were not run.
- **Argo Workflows** examples were not run through `argo lint`; the Hera example is copied from upstream docs.
- **Argo Rollouts** YAML examples were not parsed, and the linter was not run over them.

## Before sharing

There is no `LICENSE`; choose one (and get any required approval) before publishing. `projects/` is ignored by the workspace repository, so this directory is not under version control.

Created using Anthropic Claude. Keep on internal versions until a person has reviewed and verified it.
