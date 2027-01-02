# Operations

Upstream: `docs/workflow-controller-configmap.md`, `docs/scaling.md`, `docs/running-at-massive-scale.md`,
`docs/high-availability.md`, `docs/workflow-archive.md`, `docs/offloading-large-workflows.md`, `docs/metrics.md`,
`docs/environment-variables.md`, `docs/cost-optimisation.md`.

## Install scope

- Cluster install (ClusterRoles) or namespace install (`--namespaced`, optionally `--managed-namespace <ns>`) on both controller and server.
- Do not let users create workflows in the controller's namespace.
- Config is the `workflow-controller-configmap` ConfigMap in the controller namespace.
- Release manifests or the community Helm chart (argoproj/argo-helm).

## GC and retention (**destructive** by design)

| Setting | Effect |
|---|---|
| `ttlStrategy.secondsAfterCompletion` / `AfterSuccess` / `AfterFailure` | delete Workflow CRs |
| `podGC.strategy`: `OnPodCompletion`, `OnPodSuccess`, `OnWorkflowCompletion`, `OnWorkflowSuccess` | delete pods; also `labelSelector`, `deleteDelayDuration` |
| `volumeClaimGC` | delete workflow PVCs (default only on success) |
| controller `retentionPolicy: {completed, failed, errored}` | keep at most N |
| CronWorkflow history limits | keep N per schedule |
| `persistence.archiveTTL` | delete archive rows; GC every `ARCHIVED_WORKFLOW_GC_PERIOD` (24h) |

Without GC, completed workflows stay in etcd and in controller memory. Set defaults through `workflowDefaults`:

```yaml
data:
  workflowDefaults: |
    spec:
      ttlStrategy: {secondsAfterSuccess: 3600, secondsAfterFailure: 259200}
      podGC: {strategy: OnPodSuccess}
      activeDeadlineSeconds: 86400
  parallelism: "200"
  namespaceParallelism: "50"
  resourceRateLimit: |
    limit: 10
    burst: 25
  executor: |
    resources:
      requests: {cpu: 100m, memory: 64Mi}
      limits: {memory: 512Mi}
```

Values are examples, not recommendations. A namespace label `workflows.argoproj.io/parallelism-limit` overrides `namespaceParallelism`.

## Archive and offload

```yaml
  persistence: |
    archive: true
    nodeStatusOffLoad: true
    archiveTTL: 30d
    clusterName: example-cluster
    connectionPool: {maxIdleConns: 10, maxOpenConns: 50}
    postgresql:
      host: db.example.internal
      port: 5432
      database: argo
      tableName: argo_workflows
      ssl: true
      sslMode: require
      userNameSecret: {name: argo-db, key: username}
      passwordSecret: {name: argo-db, key: password}
```

- PostgreSQL, MySQL or MariaDB. Controller and server both need network access.
- Since 4.1: `awsRDSToken: {enabled: true, region: ...}` (with `ssl: true`) replaces `passwordSecret` for RDS IAM auth; `azureToken` for Entra ID.
- The controller migrates the schema on start and fails to start if migration fails. Back up before upgrades.
  `skipMigration: true` skips it. Do not follow advice to drop tables without accepting loss of the archive.
- Archive stores workflow records, not logs. `archiveLabelSelector` limits what is archived.
- `argo archive list|get|resubmit|retry|delete` (delete is **destructive**).
- `clusterName` separates clusters sharing one database.

## Tuning the controller

| Symptom | Knob (default) |
|---|---|
| Workflow queue backlog | `--workflow-workers` (32) |
| TTL deletion lag | `--workflow-ttl-workers` (4) |
| Pod GC lag | `--pod-cleanup-workers` (4) |
| Cron late | `--cron-workflow-workers` (8) |
| Archive lag | `--workflow-archive-workers` (8) |
| "client-side throttling" log lines | `--qps` (20), `--burst` (30) |
| API server overload | `resourceRateLimit`, `parallelism`, `DEFAULT_REQUEUE_TIME` (10s; upstream suggests 1m for long-running nodes) |
| Very wide workflows | `MAX_OPERATION_TIME` (30s), per-workflow `parallelism` |

- Memory is mostly informer caches: every live Workflow and pod. Reduce objects before adding memory. 4.1 strips `managedFields` from caches.
- Priority: `spec.priority` (higher first) orders queued work.
- Shard with namespaced installs or `instanceID` (workflows need the label `workflows.argoproj.io/controller-instanceid`, CLI `--instanceid`).
- Cache semaphore sizes with `semaphoreLimitCacheSeconds` in heavily locked setups.
- Extra transient errors: `TRANSIENT_ERROR_PATTERN`.

## Availability

- One controller replica plus `LEADER_ELECTION_DISABLE=true` needs Deployment strategy `Recreate`; otherwise two pods reconcile at once.
- With leader election, a standby is safe under `RollingUpdate`. A slow API server can cause lease loss.
- argo-server is stateless: two or more replicas across zones, with a PodDisruptionBudget.
- Set requests on both. Running pods continue while the controller is down.
- Optional `failedPodRestart: {enabled: true, maxRestarts: 3}` recreates pods that failed before main started (Evicted, NodeShutdown, NodeAffinity, UnexpectedAdmissionError).

## Metrics

Controller endpoint: `https://<controller>:9090/metrics` (`metricsConfig.secure`, `port`, `path`, `enabled`, `modifiers`).
OpenTelemetry export is also supported (`docs/telemetry-configuration.md`). Prometheus names are prefixed `argo_workflows_`;
counters gain `_total`.

| Metric (without prefix) | Watch for |
|---|---|
| `gauge{phase}` | Running or Pending buildup |
| `total_count{phase,namespace}` | failure rate |
| `queue_depth_gauge`, `queue_latency`, `workers_busy_count` | controller saturation |
| `operation_duration_seconds` | slow reconciles |
| `k8s_request_total{status_code}` | 429 and 5xx from the API |
| `client_rate_limiter_latency` | raise qps and burst |
| `resource_rate_limiter_latency` | `resourceRateLimit` biting |
| `pod_pending_count{reason}`, `pod_missing`, `pod_restarts_total` | capacity and node churn |
| `error_count{cause}`, `log_messages{level}` | controller errors |
| `is_leader` | zero or two leaders |
| `locks_held`, `locks_pending` | lock contention |
| `cronworkflows_triggered_total`, `cronworkflows_concurrencypolicy_triggered` | missed or suppressed schedules |
| `deprecated_feature` | upgrade blockers |

Custom metrics go under `metrics.prometheus` (workflow or template) with `gauge`, `counter` or `histogram`. Keep label cardinality low;
never label with workflow or pod names.

## Routine checks (read-only)

```bash
kubectl get wf -A --no-headers | wc -l
kubectl get wf -A -l workflows.argoproj.io/phase=Running
kubectl -n <argo-ns> get deploy,pods
kubectl -n <argo-ns> get cm workflow-controller-configmap -o yaml
argo cron list -A
```
