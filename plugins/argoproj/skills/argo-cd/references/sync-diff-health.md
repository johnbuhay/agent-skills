# Sync, diff, health and actions

Upstream: `docs/user-guide/sync-options.md`, `sync-waves.md`, `diffing.md`,
`diff-strategies.md`, `docs/operator-manual/health.md`, `resource_actions.md`.

## Sync options

`spec.syncPolicy.syncOptions` (app) or annotation
`argocd.argoproj.io/sync-options` (resource, comma-separated).

| Option | Effect |
| --- | --- |
| `Prune=false`, `Delete=false` | Keep the object on prune / on app deletion |
| `Prune=confirm`, `Delete=confirm` | Wait for approval |
| `PruneLast=true` | Prune after everything else is healthy |
| `PrunePropagationPolicy=foreground\|background\|orphan` | GC policy (default foreground) |
| `CreateNamespace=true` | With `managedNamespaceMetadata` for labels and annotations |
| `ServerSideApply=true` | `--server-side --force-conflicts` |
| `ApplyOutOfSyncOnly=true` | Apply only changed objects (large apps) |
| `RespectIgnoreDifferences=true` | Apply ignore rules during sync too (existing objects only) |
| `SkipDryRunOnMissingResource=true` | CRD created outside this sync |
| `FailOnSharedResource=true` | Refuse objects owned by another app |
| `Validate=false` | Skip schema validation |
| `Replace=true` | `kubectl replace/create`; beats SSA; destructive |
| `Force=true,Replace=true` | Delete and recreate; destructive |
| `ClientSideApplyMigration=false` | Do not take over client-side managed fields |
| `SkipHealthCheck=true` (resource, 3.7+) | Wave does not wait for health |

3.7+ `syncPolicy.manualDefaults` sets defaults for manual syncs; when the object
is present, `prune` defaults to **true** unless set to false.

## Order: phases and waves

Phases: `PreSync`, `Sync`, `PostSync`, plus `SyncFail`, `Skip`, `PreDelete`,
`PostDelete`. Order within a sync: phase, then
`argocd.argoproj.io/sync-wave` (integer, default 0, may be negative), then kind,
then name. Each wave waits for health; 2s delay between waves
(`ARGOCD_SYNC_WAVE_DELAY`). Pruning runs in reverse wave order. Hooks do not run
on selective sync.

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: db-migrate
  annotations:
    argocd.argoproj.io/hook: PreSync
    argocd.argoproj.io/hook-delete-policy: BeforeHookCreation
    argocd.argoproj.io/sync-wave: "-1"
spec:
  backoffLimit: 1
  template:
    spec:
      restartPolicy: Never
      containers:
        - name: migrate
          image: <registry>/migrate:<tag>
```

Delete policies: `BeforeHookCreation` (default), `HookSucceeded`, `HookFailed`.
Hooks run on every sync, so make them idempotent. A PreSync hook cannot use a
Secret or ServiceAccount that the same app creates in the Sync phase. Do not use
`ttlSecondsAfterFinished` on hook Jobs.

## Diffing

Strategies: client-side three-way (default), and server-side dry-run diff.
Server-side is on when `controller.diff.server.side: "true"`, the annotation
`argocd.argoproj.io/compare-options: ServerSideDiff=true` is set, or (3.6+) the
app uses `ServerSideApply=true`. `ServerSideDiff=false` opts out.
`IncludeMutationWebhook=true` shows webhook changes. It adds API server load and
runs validating webhooks at diff time.

```yaml
spec:
  ignoreDifferences:
    - group: apps
      kind: Deployment
      jsonPointers: [/spec/replicas]
    - group: admissionregistration.k8s.io
      kind: MutatingWebhookConfiguration
      jqPathExpressions: ['.webhooks[]?.clientConfig.caBundle']
    - group: '*'
      kind: '*'
      managedFieldsManagers: [kube-controller-manager]
  syncPolicy:
    syncOptions: [RespectIgnoreDifferences=true]
```

- Escape `/` in pointers as `~1`. JQ evaluation times out after 1s
  (`ignore.normalizer.jq.timeout`).
- 3.6+ per-resource annotation `argocd.argoproj.io/ignore-differences`
  (JSON pointers only).
- Instance-wide: `resource.customizations.ignoreDifferences.<group>_<kind>` or
  `.all` in `argocd-cm`.
- `resource.customizations.ignoreResourceUpdates.*` reduces reconcile churn from
  noisy fields; it does not change diff results.
- Keep rules narrow. A broad rule hides real drift.

## Health

Built-in checks cover core workloads, Service, Ingress, PVC, Job, CronJob, HPA,
and many CRDs under `resource_customizations/`. App health aggregates its
resources (3.4+: `Missing` only if all are missing). The `Application` kind has
no built-in check, so app-of-apps waves need one:

```yaml
# argocd-cm
data:
  resource.customizations.health.argoproj.io_Application: |
    hs = {}
    hs.status = "Progressing"
    hs.message = ""
    if obj.status ~= nil and obj.status.health ~= nil then
      hs.status = obj.status.health.status
      if obj.status.health.message ~= nil then
        hs.message = obj.status.health.message
      end
    end
    return hs
```

Custom check rules: key is `...health.<group>_<kind>` (core kinds: kind only);
guard every `obj.status` access; compare `observedGeneration`; return
`Healthy`, `Progressing`, `Degraded` or `Suspended`. Lua standard libraries are
off unless `resource.customizations.useOpenLibs.<group>_<kind>`. Wildcards work
only under the single `resource.customizations` key.
`argocd.argoproj.io/ignore-healthcheck: "true"` removes a resource from app
health.

## Resource actions

```yaml
# argocd-cm
data:
  resource.customizations.actions.batch_CronJob: |
    mergeBuiltinActions: true
    discovery.lua: |
      actions = {}
      actions["suspend"] = {["disabled"] = obj.spec.suspend == true}
      return actions
    definitions:
      - name: suspend
        action.lua: |
          obj.spec.suspend = true
          return obj
```

Without `mergeBuiltinActions: true` a custom block replaces built-ins. Actions
change live state outside Git, so self-heal may revert them. Control them with
RBAC `action/<group>/<kind>/<name>`. Test with
`argocd admin settings resource-overrides run-action`. Run:
`argocd app actions run <app> <action> --kind <kind> --resource-name <name>`
(mutating).
