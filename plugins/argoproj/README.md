# argoproj

A Claude Code plugin for developing and operating the [Argo projects](https://github.com/argoproj).

**Status (2027-01-01):** version 0.1.0. Passes `claude plugin validate`. Not yet used against a live cluster.

## Install

```text
/plugin marketplace add johnbuhay/agent-skills
/plugin install argoproj@johnbuhay-marketplace
```

Start a new session afterwards.

## What is included

| Part | Contents |
|---|---|
| Project skills | `argo-cd`, `argo-workflows`, `argo-events`, `argo-rollouts`, `argo-helm`, `argo-ui`: operations, troubleshooting, authoring, security, upgrades and contributing, in reference files loaded on demand |
| `argo-platform` skill | Which project does what, how they combine, fleet topology |
| Command skills | `/argoproj:diagnose`, `/argoproj:lint`, `/argoproj:upgrade-check` |
| Agents | `argo-operator` (investigate, propose), `argo-developer` (manifests, code) |
| `scripts/argo-triage.py` | Unhealthy objects in a cluster. Reads only. Needs `kubectl` |
| `scripts/argo-lint.py` | Static checks on Argo manifests. Needs `uv`, or Python with PyYAML |
| `hooks/guard.py` | Asks before commands that delete or change Argo state |

The guard is a seatbelt, not a security boundary: it does not expand aliases, variables, scripts or `sh -c` strings. Cluster RBAC is the real control.

No MCP server is bundled and the plugin stores no credentials. It acts through the CLIs you already have (`argocd`, `argo`, `kubectl`, `helm`, `gh`).

## Versions the content was checked against

Argo CD v3.6.7 (also 3.4, 3.5, 3.7.0-rc1), Workflows v4.1.8 and v4.0.17, Events v1.9.14, Rollouts v1.11.0, charts `argo-cd` 10.20.14, `argo-workflows` 2.0.23, `argo-events` 2.5.1, `argo-rollouts` 2.44.2. These go stale: `/argoproj:upgrade-check` looks up current releases.

## Tests

From the repository root (the linter tests are skipped without `uv`):

```bash
python3 -m unittest discover -s plugins/argoproj/tests
```

## Not verified

- **No live cluster:** no example was applied, no upgrade or migration was exercised, and no PromQL was run. `argo-triage.py` was run only against a fake `kubectl`.
- **Istio and AWS behaviour** (sidecars with workflow and EventBus pods, TLS passthrough, webhook routing, EKS Pod Identity, IAM action lists) is largely general knowledge or inference, not upstream source.
- **Recommendations** such as PromQL thresholds, ring rollouts and regional topology are judgment, not upstream guidance.
- **Examples:** the Argo Workflows examples were not run through `argo lint`, and the Argo Rollouts YAML was not parsed or linted.
- **`argo-ui`:** linking, tests and Storybook were not run.

Created using Anthropic Claude. Keep on internal versions until a person has reviewed and verified it.
