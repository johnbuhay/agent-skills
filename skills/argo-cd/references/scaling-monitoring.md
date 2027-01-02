# HA, performance, metrics and alerting

Upstream: `docs/operator-manual/high_availability.md`, `metrics.md`,
`reconcile.md`, `dynamic-cluster-distribution.md`.

## HA

- Use `manifests/ha/install.yaml` (3+ nodes, Redis HA with three members).
- argocd-server: 3+ replicas and `ARGOCD_API_SERVER_REPLICAS` to match.
- repo-server: scale replicas. 3.7+ can reject at capacity
  (`--max-concurrent-grpc-requests`, `--parallelism-limit-fail-fast`) and expose
  `argocd_repo_server_active_requests` for an HPA.
- Dex keeps state in memory: one replica.

## Controller sharding

Shards are per cluster, so one very large cluster cannot be split.

```yaml
# StatefulSet patch: replicas and the env var must match
spec:
  replicas: 3
  template:
    spec:
      containers:
        - name: argocd-application-controller
          env:
            - name: ARGOCD_CONTROLLER_REPLICAS
              value: "3"
```

- `controller.sharding.algorithm`: `legacy` (default, uneven), `round-robin` or
  `consistent-hashing` (both experimental).
- Pin a cluster with `shard` in its Secret.
- Inspect: `argocd admin cluster shards`, `argocd admin cluster stats`.
- Dynamic cluster distribution is alpha.

## Tuning

| Pressure | Levers |
| --- | --- |
| Reconcile queue backlog | `controller.status.processors` (20), `controller.operation.processors` (10); upstream uses 50/25 for about 1000 apps |
| Controller memory | `resource.exclusions`, `resource.respectRBAC`, shard, `GOMEMLIMIT` at 80-90% of the limit, `ARGOCD_APPLICATION_TREE_SHARD_SIZE` |
| Reconcile churn | `ignoreResourceUpdates` customizations; 3.7+ `controller.reconciled.at.heartbeat` |
| Cluster list expires (`continue parameter is too old`) | `controller.cluster.cache.list.page.buffer.size` |
| repo-server CPU/OOM | replicas, `reposerver.parallelism.limit`, memory |
| Slow Git | webhooks, longer `timeout.reconciliation`, `ARGOCD_GIT_ATTEMPTS_COUNT`, `depth` shallow clone, 3.7+ `--git-ls-remote-optimized` |
| Monorepo | `manifest-generate-paths`, fully qualified refs, avoid tools that write into the checkout |
| Webhook storms | `webhook.refresh.jitter` (3.5+), `server.webhook.refresh.workers` |
| Timeouts | `controller.repo.server.timeout.seconds`, `ARGOCD_EXEC_TIMEOUT` |
| Huge UI responses | `ARGOCD_GRPC_MAX_SIZE_MB` (200) |

`manifest-generate-paths` is semicolon-separated; relative paths resolve from the
app path. Omit a needed shared path and changes are silently not rendered.

Profiling: `<component>.profile.enabled` in `argocd-cmd-params-cm`, then pprof on
the metrics port.

## Metrics endpoints

| Component | Service:port |
| --- | --- |
| application-controller | `argocd-metrics:8082` |
| argocd-server | `argocd-server-metrics:8083` |
| repo-server | `argocd-repo-server:8084` |
| applicationset-controller | 8080 |
| notifications-controller | 9001 |
| commit-server | `argocd-commit-server:8087` |

Key series: `argocd_app_info` (labels `sync_status`, `health_status`,
`project`, `name`), `argocd_app_sync_total` (`phase`), `argocd_app_reconcile`,
`argocd_app_k8s_request_total`, `argocd_cluster_connection_status`,
`argocd_cluster_cache_age_seconds`, `argocd_kubectl_exec_pending`,
`argocd_git_request_total`, `argocd_git_fetch_fail_total`,
`argocd_repo_pending_request_total`, `argocd_redis_request_total` (`failed`),
`argocd_appset_info`, `argocd_notifications_deliveries_total`.

`argocd_app_labels` and `argocd_app_condition` are opt-in
(`controller.metrics.application.labels` / `.conditions`); watch cardinality.
3.7+ adds opt-in sync window metrics (`argocd_app_sync_blocked`).

## Alerts to start from

Thresholds are starting points; tune them to your fleet.

```promql
# app degraded
argocd_app_info{health_status="Degraded"} == 1                          # for 10m
# drift that autosync did not fix
argocd_app_info{sync_status!="Synced"} == 1                             # for 30m
# failed syncs
sum by (name, project) (increase(argocd_app_sync_total{phase=~"Error|Failed"}[15m])) > 0
# cluster unreachable
argocd_cluster_connection_status == 0                                   # for 5m
# slow reconcile
histogram_quantile(0.95, sum by (le) (rate(argocd_app_reconcile_bucket[10m]))) > 30
# git trouble
sum by (repo) (rate(argocd_git_fetch_fail_total[10m])) > 0              # for 15m
# controller not reporting
absent(argocd_app_info)                                                 # for 10m
```

Also alert on controller and repo-server restarts, OOM kills and CPU throttling.
Route app alerts to owners (via `argocd_app_labels` or notifications) and
platform alerts to the platform team. Starter Grafana dashboard:
`examples/dashboard.json` in the upstream repo.
