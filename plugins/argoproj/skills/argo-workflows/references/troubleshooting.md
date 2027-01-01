# Troubleshooting

Upstream: `docs/faq.md`, `docs/tolerating-pod-deletion.md`, `docs/debug-pause.md`, `docs/workflow-rbac.md`.

Order: workflow status and message, node tree (`argo get`), pod events, `init` then `main` then `wait` logs, controller logs.

## Nothing happens

| Symptom | Check |
|---|---|
| Workflow has no status | controller down or not leader; namespace outside `--managed-namespace`; `instanceID` label mismatch; missing CRDs or RBAC |
| Workflow `Pending` | controller or namespace `parallelism`; lock wait (`.status.synchronization`) |
| Node `Pending`, no pod | template lock or `parallelism`; `resourceRateLimit`; ResourceQuota (controller log) |
| Pod `Pending` | scheduling, image pull, PVC binding, affinity across zones: `kubectl describe pod` |
| CronWorkflow not firing | `suspend`, `timezone`, `concurrencyPolicy: Forbid` with an active run, `when`, `stopStrategy`, `startingDeadlineSeconds` |

## Errors

| Message or sign | Cause and fix |
|---|---|
| `workflowtaskresults ... is forbidden` in `wait` | workflow ServiceAccount lacks `create` and `patch` on `workflowtaskresults` |
| `workflowtasksets` forbidden in agent pod | add `list`, `watch` on `workflowtasksets` and `patch` on `workflowtasksets/status` |
| Exit code 64 | emissary itself failed, or a containerSet dependency was killed |
| Command lookup fails for an image | set `command`; or fix registry access; `images` cache may be stale for a reused tag |
| `etcdserver: request is too large` | submit through argo-server (`ARGO_SERVER`); shrink spec; use templates |
| `offload node status is not supported` | status too big even compressed: enable `nodeStatusOffLoad`, or split the workflow |
| `Too long: must have at most 1048576` | memoization ConfigMap full: split caches or shrink outputs |
| `Waited for ...s due to client-side throttling` | raise `--qps` / `--burst` |
| Consumer of a skipped output fails | see outputs of skipped nodes in [authoring.md](authoring.md) |
| Expression fails on hyphenated name | index syntax `steps['a-b']` |
| Maximum recursion depth | limit is 100 template calls; `DISABLE_MAX_RECURSION=true` removes the guard |
| `DeadlineExceeded` | `activeDeadlineSeconds` or `timeout`; check which level set it |
| OOMKilled in `wait` or `init` | large artifacts: raise `executor.resources`, or use a volume |
| Exit 137 or 143 on a sidecar only | expected: Argo stopped it; not a failure by itself |

## Pod finished but node still Running

1. `kubectl -n <ns> get pod <pod> -o jsonpath='{range .status.containerStatuses[*]}{.name}={.state}{"\n"}{end}'`
2. An injected sidecar still running: see [istio-eks.md](istio-eks.md).
3. `wait` still running: uploading a large artifact or log, or artifact endpoint unreachable.
4. Task result missing: `kubectl -n <ns> get workflowtaskresults -l workflows.argoproj.io/workflow=<wf>`; check RBAC.
   After `TASK_RESULT_TIMEOUT_DURATION` (10m) the controller stops waiting.
5. Controller lag: queue metrics and logs.

## Pod vanished

Node drain, spot reclaim, eviction or manual deletion gives an `Error` node (`pod deleted`). Use `retryPolicy: OnError`,
a `podDisruptionBudget`, `failedPodRestart` for never-started pods, and `safe-to-evict` annotations suited to your autoscaler.

## Artifacts

| Sign | Check |
|---|---|
| `AccessDenied` | which identity: pod, server or GC; role annotation or association; prefix policy; KMS |
| Fails in `init` only, with a mesh | network not ready before sidecar: [istio-eks.md](istio-eks.md) |
| `NoCredentialProviders` or IMDS timeouts | `useSDKCreds: true`, ServiceAccount wiring |
| Wrong region or redirect | set `region` and endpoint |
| Missing output file | path not written, or container exited early |
| Workflow stuck `Terminating` | artifact GC finalizer: [artifacts.md](artifacts.md) |

## Debugging inside a step

Set `ARGO_DEBUG_PAUSE_BEFORE` or `ARGO_DEBUG_PAUSE_AFTER` to `"true"` on the template env, then
`kubectl debug -it <pod> --image=<debug-image> --target=main` (**mutating**: adds an ephemeral container).
Release by creating `/var/run/argo/ctr/main/before` or `.../after`. Remove the variables afterwards; a paused pod holds resources.
Controller config `podSpecLogStrategy: {failedPod: true}` logs failing pod specs (may expose env values).

## Recovery (**mutating**)

| Command | Use |
|---|---|
| (inspect first) | `retry` has no dry run |
| `argo retry <wf>` | rerun failed nodes in place |
| `argo retry <wf> --restart-successful --node-field-selector <sel>` | also rerun chosen successful nodes |
| `argo resubmit --memoized <wf>` | new workflow reusing successful steps |
| `argo stop` / `argo terminate` | with / without exit handlers |

Confirm the steps are idempotent before any rerun.
