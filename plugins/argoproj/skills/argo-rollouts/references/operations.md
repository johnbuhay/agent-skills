# Operations

Upstream: `docs/features/rollback.md`, `scaledown-aborted-rs.md`, `restart.md`,
`notifications.md`, `controller-metrics.md`, `docs/controller-flags.md`.

## Contents

CLI; update lifecycle; rollback; without the plugin; Argo CD; notifications;
controller metrics; running the controller.

## CLI (`kubectl argo rollouts`)

Read-only: `list rollouts [-A]`, `get rollout NAME [-w]`, `get experiment NAME`,
`status NAME [-t 10m]` (watches by default), `lint -f FILE`, `version`,
`dashboard` (serves a UI that can also mutate).
Mutating: `set image NAME container=IMAGE`, `pause`, `promote [--full]`, `abort`,
`retry rollout|experiment`, `undo [--to-revision=N]`, `restart [--in 10m]`,
`create`, `terminate analysisrun|experiment`.

## Update lifecycle

- **Pause**: `spec.paused` (manual) or `status.pauseConditions` (step,
  blue-green, inconclusive analysis). `promote` clears both.
- **Promote**: one step. `--full` also works for blue-green and skips analysis,
  but still waits for new pods to be available. It does not apply to an aborted
  canary; `retry` first. (`--skip-current-step` and `--skip-all-steps` are
  deprecated.)
- **Abort**: traffic to stable, new ReplicaSet scaled down after
  `abortScaleDownDelaySeconds`, phase `Degraded`, step index 0. Replica-based
  canaries roll back at the pace of `maxSurge` and `maxUnavailable`. To recover:
  push a fixed template, restore the previous one (healthy at once), or `retry`.
- **Template or steps changed mid-update**: status resets and steps start over.
  A third version replaces the canary; rollback still means the stable version.
- **Restart**: evicts pods created before `spec.restartAt`, up to
  `maxUnavailable` at a time (at least one), honouring PDBs. One replica means
  downtime.

## Rollback

| Target | Behaviour |
| --- | --- |
| Current stable revision, mid-update | skips steps and analysis |
| Blue-green ReplicaSet still within its scale-down delay | immediate switch |
| Within `rollbackWindow.revisions` (since v1.4) | fast-tracked past steps and analysis |
| Anything older | a normal update: all steps and analysis run |

`undo` patches the live pod template (of the referenced workload when
`workloadRef` is used). Under GitOps the next sync reverts it: revert in Git, or
disable auto-sync first.

## Without the plugin (mutating)

```bash
# abort
kubectl -n NS patch rollout NAME --subresource=status --type=merge -p '{"status":{"abort":true}}'
# retry
kubectl -n NS patch rollout NAME --subresource=status --type=merge -p '{"status":{"abort":false}}'
# full promotion
kubectl -n NS patch rollout NAME --subresource=status --type=merge -p '{"status":{"promoteFull":true}}'
```

## Argo CD

- Health: Argo CD shows a paused Rollout as Suspended and an aborted one as
  Degraded. Git and cluster agree on the new version, so sync does not undo an
  abort.
- Resource actions (`argocd app actions run APP ACTION --kind Rollout
  --resource-name NAME`): `resume`, `pause`, `abort`, `retry`, `restart`,
  `promote-full`, `skip-current-step`. They are mutations: scope them with Argo CD
  RBAC.
- Ignore controller-owned fields so syncs do not reset weights mid-update:

```yaml
spec:
  ignoreDifferences:
    - group: networking.istio.io
      kind: VirtualService
      jqPathExpressions: [".spec.http[].route[].weight"]
    - group: networking.istio.io
      kind: DestinationRule
      jqPathExpressions:
        - '.spec.subsets[].labels["rollouts-pod-template-hash"]'
  syncPolicy:
    syncOptions: [RespectIgnoreDifferences=true, ApplyOutOfSyncOnly=true]
```

Managed header and mirror routes are extra `http` entries, which the weight rule
does not cover; expect OutOfSync while they exist, and check self-heal behaviour
before using them.
- Wave-ordered pipelines that wait for health will block on a paused Rollout.
- Use `argocd.argoproj.io/sync-options: PruneLast=true` on hashed ConfigMaps and
  Secrets.

## Notifications (since v1.1)

Configure in ConfigMap `argo-rollouts-notification-configmap` and Secret
`argo-rollouts-notification-secret` (controller namespace). Upstream ships
defaults in `notifications-install.yaml`. Subscribe per Rollout:

```yaml
metadata:
  annotations:
    notifications.argoproj.io/subscribe.on-rollout-aborted.slack: team-channel
```

Triggers: `on-rollout-updated`, `-step-completed`, `-paused`, `-completed`,
`-aborted`, `on-scaling-replica-set`, `on-analysis-run-running`, `-failed`,
`-error`. `--self-service-notification-enabled` also reads config from the
Rollout's namespace. Watch `notification_send_error`.

## Controller metrics (`:8090/metrics`)

| Metric | Use |
| --- | --- |
| `rollout_info{namespace,name,strategy,traffic_router,phase}` | alert on `phase=~"Abort\|Error\|InvalidSpec\|Timeout"`; long `Paused` |
| `rollout_info_replicas_{desired,updated,available,unavailable}` | progress and capacity |
| `rollout_reconcile`, `rollout_reconcile_error` | controller latency and failures |
| `rollout_duration_seconds`, `rollout_progression_duration_seconds`, `rollout_manual_pause_duration_seconds` | delivery timing (since v1.11) |
| `analysis_run_info{phase}`, `analysis_run_metric_phase` | failing or erroring analysis |
| `experiment_info` | experiments |
| `workqueue_depth`, `controller_clientset_k8s_request_total` | saturation, API throttling |

`rollout_phase` and `analysis_run_phase` are deprecated. No metrics for a fleet
region usually means no scrape config; alert on absence.

## Running the controller

- Ports: metrics 8090, `/healthz` 8080.
- HA: two or more replicas with leader election (on by default via
  `--leader-elect`).
- Scale: `--rollout-threads` (10), `--analysis-threads` (30), `--qps` (40),
  `--burst` (80). `--loglevel debug`, `--logformat json`.
- Scope: `--namespaced`, or `--instance-id` with the label
  `argo-rollouts.argoproj.io/controller-instance-id` on the resources.
- Full list: `rollouts-controller --help`.
- A controller outage pauses progress; existing pods and routes keep serving.
  Aborts, analysis and scaling of Rollouts also stop, so treat it as an alert.
