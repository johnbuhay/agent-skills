---
name: argo-workflows
description: "Operate, troubleshoot, author, secure, tune, upgrade and contribute to Argo Workflows. Use when working with Workflow, WorkflowTemplate, ClusterWorkflowTemplate or CronWorkflow manifests, the argo CLI, workflow-controller, argo-server or argoexec; for stuck, Pending or failed workflows and pods, DAG/steps, parameters, artifacts, S3 with IRSA or EKS Pod Identity, retries, locks, memoization, TTL and pod GC, workflow archive, RBAC, SSO, controller scaling, metrics, Istio sidecar problems, CI/CD or data pipelines, Hera, or 3.x to 4.x upgrades."
metadata:
  short_description: Build, schedule and troubleshoot Kubernetes workflows with Argo.
  category: Platform
---

# Argo Workflows

Checked against releases **v4.1.8** and **v4.0.17** (details mostly from the v4.1.8 tag) on **2026-12-29**.
The upstream default branch is ahead (4.2 development); items marked "unreleased" are not in any release checked.
Confirm the running version first. Behaviour differs across minors.

## Mental model

- A `Workflow` is a CR. The **workflow-controller** reconciles it into pods, one pod per container, script, containerSet, resource or data node.
- `steps` and `dag` templates only orchestrate. `suspend` runs no pod. `http` and `plugin` run in a shared per-workflow **agent** pod.
- In each pod, `argoexec` wraps the user command (**emissary**), an `init` container stages inputs and a `wait` container saves outputs.
- The executor reports results in `WorkflowTaskResult` CRs. It does not write the Workflow object.
- **argo-server** serves the UI and API (and archive reads). Workflows run without it.
- State lives in etcd (1 MB object limit), optionally offloaded or archived to SQL. Artifacts and logs live in object storage.
- Only one controller replica is active (leader election). Scale it up, or shard by namespace or instance ID. It does not scale out.

## Decision rules

| Question | Choose |
|---|---|
| Linear stages | `steps` |
| Fan-in, partial failure logic | `dag` with `depends` |
| Small values between tasks | output parameters |
| Files or large data | artifacts (or a shared PVC when data is large and reused) |
| Reuse across namespaces | `ClusterWorkflowTemplate`; otherwise `WorkflowTemplate` |
| Schedule | `CronWorkflow` with `schedules` (list) |
| Transient infrastructure failure | `retryStrategy` with `OnError` or `OnTransientError`; controller `failedPodRestart` for never-started pods |
| Limit concurrency | `parallelism` inside one workflow; mutex or semaphore across workflows; controller `parallelism` / `namespaceParallelism` globally |
| Call an HTTP API | `http` template (no pod per call) |
| Untrusted submitters | `templateReferencing: Strict` or `Secure` plus per-namespace service accounts and artifact credentials |

## Safe triage (read-only first)

```bash
kubectl -n <ns> get wf                                      # phase overview
kubectl -n <ns> get wf <wf> -o jsonpath='{.status.phase}{" "}{.status.message}{"\n"}'
argo get -n <ns> <wf>                                       # node tree with messages
kubectl -n <ns> get pods -l workflows.argoproj.io/workflow=<wf>
kubectl -n <ns> describe pod <pod>                          # scheduling, pull, sidecar state
argo logs -n <ns> <wf>                                      # main container logs
kubectl -n <ns> logs <pod> -c wait                          # also -c init
kubectl -n <argo-ns> logs deploy/workflow-controller --since=15m | grep <wf>
```

Do not start with `retry`, `resubmit`, `delete`, `stop` or `terminate`. Capture `kubectl get wf <wf> -o yaml` and logs before any of them.
Retry deletes failed pods and their logs.

## Commands that change state

| Command | Effect |
|---|---|
| `argo submit`, `argo resubmit` | **Mutating.** New workflow; repeats side effects |
| `argo retry` | **Mutating.** Deletes pods of reset nodes and reruns them in place |
| `argo suspend` / `resume` / `node set` | **Mutating.** `resume` releases approval gates |
| `argo stop` | **Disruptive.** Ends the run, exit handlers still execute |
| `argo terminate` | **Disruptive.** Ends the run, exit handlers do **not** execute |
| `argo delete` | **Destructive.** Also triggers `OnWorkflowDeletion` artifact GC. `--all`, `-A`, `--force` widen the damage; use `--dry-run` first |
| `argo archive delete` | **Destructive.** Removes the archived record |

## Best practices

- Put logic in `WorkflowTemplate`s in Git; submit with `workflowTemplateRef`.
- Set on every workflow (or via `workflowDefaults`): dedicated `serviceAccountName`, `ttlStrategy`, `podGC`, `activeDeadlineSeconds`, resource requests, non-root `securityContext`.
- Archive workflows and archive logs before enabling aggressive GC.
- Include `{{workflow.uid}}` in explicit artifact keys so runs never collide.
- Run `argo lint` in CI, and `argo convert` when moving to 4.x.
- Keep server and CLI on the controller's version.

## References

| File | Load for |
|---|---|
| [architecture.md](references/architecture.md) | components, pod layout, template types, state flow |
| [authoring.md](references/authoring.md) | manifests: DAG, steps, parameters, templates, cron, retries, locks, memoize, hooks |
| [artifacts.md](references/artifacts.md) | artifact repositories, S3 with IRSA or Pod Identity, artifact GC, plugins |
| [operations.md](references/operations.md) | install scope, GC, archive, offload, tuning, scaling, HA, metrics |
| [troubleshooting.md](references/troubleshooting.md) | symptom to cause to fix |
| [istio-eks.md](references/istio-eks.md) | Istio sidecars, EKS identity, multi-region notes |
| [security.md](references/security.md) | RBAC, service accounts, SSO, restrictions, pod hardening |
| [strategies.md](references/strategies.md) | CI/CD and data pipeline patterns, plugins, SDKs (Hera) |
| [upgrading.md](references/upgrading.md) | 3.x to 4.x, minor to minor, rollback cautions |
| [development.md](references/development.md) | repo layout, build, test, codegen, PR rules |

---
