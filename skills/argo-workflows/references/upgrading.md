# Upgrading

Upstream: `docs/upgrading.md` (read it at the **target tag**), `docs/deprecations.md`, `docs/releases.md`, release notes.

Argo Workflows does not follow semantic versioning: minor releases may break. Two minor lines get patches.
Server and CLI should match the controller. v4.1.8 lists tested Kubernetes v1.34 and v1.36.

## Procedure

1. Read every section between current and target versions.
2. Back up: CRs (`kubectl get wftmpl,cwftmpl,cronwf,wf -A -o yaml`), controller ConfigMap, RBAC, and the archive database.
3. Lint all stored manifests with the **target** CLI: `argo lint --offline <dir>`.
4. Apply CRDs, then controller, then server (**mutating**). Full CRDs need server-side apply:
   `kubectl apply --server-side --kustomize "https://github.com/argoproj/argo-workflows/manifests/base/crds/full?ref=<tag>"`
5. Drain or wait for long-running and suspended workflows when the notes mention engine or status changes.
6. Verify: controller logs, `error_count`, a canary workflow with artifacts, cron firing, SSO login, UI artifact download.
7. Roll one region or cluster at a time.

## 3.x to 4.x

Reach the newest 3.7 patch first and clear `deprecated_feature` metrics.

| Change | Action |
|---|---|
| CronWorkflow `schedule` removed | `schedules: [...]` |
| `synchronization.mutex` / `semaphore` removed | `mutexes` / `semaphores` lists |
| `podPriority` removed | `podPriorityClassName` (not converted automatically) |
| Python SDK removed | Hera |
| Log levels reduced to `debug`, `info`, `warn`, `error` | check flags and log filters |
| Release manifests ship full CRDs | server-side apply; minimal CRDs still work with fewer features |
| Go module is `/v4`; many functions take `context` with a logger | update imports and calls |

`argo convert <files>` rewrites Workflows, templates and CronWorkflows to the new syntax (not `podPriority`). Review the diff.

## From 3.5 or 3.6, on the way

- 3.6: metrics renamed and reshaped (rebuild dashboards); `--basehref` to `--base-href`; insecure pod patch fallback removed
  (needs `workflowtaskresults` RBAC); PostgreSQL archive column migrates `json` to `jsonb` with an exclusive table lock.
- 3.7: images only on `quay.io`; `pods_total_count` became a counter; custom counters became counters with `_total`;
  custom metric names keep dots and dashes (`PROMETHEUS_LEGACY_NAME_VALIDATION_SCHEME=true` restores); `value` now beats
  `valueFrom.configMapKeyRef` when overriding template parameters.

## Patch-level behaviour changes

| Version | Change |
|---|---|
| 4.0.7, 3.7.16 | skipped/omitted outputs are absent; `nil` output expressions fail without `valueFrom.default` |
| 4.1.2 | new SSO session token format: one forced re-login, refetch `argo auth token` |
| 4.1.8, 4.0.17 | `sprig.getHostByName` removed |
| 4.1.9, 4.0.18 (not yet released at check date) | `Strict`/`Secure` reject a submitter's own `configMapKeyRef` parameters |

## 4.1

- Controller caches drop `managedFields` (less memory).
- `argo archive` accepts name or UID (`--uid`, `--name`).
- `INFORMER_WRITE_BACK` removed.
- New: database IAM auth, `zstd`/`brotli` status compression (changing algorithm makes downgrade unsafe).

## 4.2 preview (unreleased; verify at release)

- Stop, terminate, suspend, resume, node set and retry go through a new `WorkflowAction` CRD: install CRDs and RBAC first,
  or **no workflows run**; controller before or with server.
- DAG and Steps share one engine; rollback with running expanded Steps workflows leaves them stuck.
- containerSet no longer kills siblings on first failure.
- Template `timeout` no longer raises a smaller `activeDeadlineSeconds`.
- Java SDK needs Java 11; version tags lose the `v`.
- gRPC gateway v2: error body shape and event stream shape change.

## Rollback

Controller and server images can be rolled back, but check: database migrations are not reverted, new fields are pruned
by older CRDs if CRDs are downgraded, and newer compression algorithms are unreadable to old binaries.
Do not delete CRDs during rollback: that **destroys all Argo resources**.
