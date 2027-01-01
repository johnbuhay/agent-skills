# Troubleshooting

Upstream: `docs/faq.md`, `docs/operator-manual/troubleshooting.md`.

Order: conditions and operation message, then the owning component's log.

```bash
kubectl -n argocd get application <app> -o jsonpath='{.status.conditions}'
kubectl -n argocd get application <app> -o jsonpath='{.status.operationState.phase}: {.status.operationState.message}'
argocd app get <app> --show-operation
```

Condition types: `ComparisonError`, `InvalidSpecError`, `SyncError`,
`DeletionError`, `UnknownError`, `SyncWarning`, `SharedResourceWarning`,
`RepeatedResourceWarning`, `ExcludedResourceWarning`, `OrphanedResourceWarning`,
`AutoSyncPausedWarning`.

## Cannot render or compare (sync `Unknown`)

| Symptom | Check |
| --- | --- |
| `ComparisonError` manifest generation failed | Run the same `helm template` / `kustomize build` with the server's tool versions; repo-server logs |
| "Manifest generation error (cached)" | Fix the source, then `argocd app get <app> --hard-refresh` |
| `context deadline exceeded` | repo-server saturation: more replicas, `--repo-server-timeout-seconds`, `ARGOCD_EXEC_TIMEOUT` (90s default) |
| Repo auth or host errors | Repository Secret, `repo-creds` prefix match, `argocd-ssh-known-hosts-cm`, `argocd-tls-certs-cm`; some Git hosts need the `.git` suffix |
| Cluster unreachable | [multicluster](multicluster.md); `argocd cluster get <server>` |
| `InvalidSpecError` | Project forbids repo or destination, or destination is ambiguous or unknown |

## `OutOfSync` that will not clear

1. `argocd app diff <app>` and identify the field.
2. Cause, then fix:
   - Server defaulting or normalization (`1000m` to `1`, `8760h` to `8760h0m0s`):
     write the normalized form, or `knownTypeFields` for CRDs.
   - A controller or mutating webhook writes the field:
     `ignoreDifferences` plus `RespectIgnoreDifferences=true`, or
     `ServerSideDiff=true,IncludeMutationWebhook=true`.
   - Field not in the CRD or API schema (silently dropped): fix the manifest.
   - Random values in Helm (`randAlphaNum`, `lookup`-less secrets): pin them.
   - Extra object awaiting prune: sync with prune, or `IgnoreExtraneous`.
   - Another tool writes `app.kubernetes.io/instance` (label tracking): switch to
     annotation tracking.
   - Two apps own one object (`SharedResourceWarning`): give it one owner.
3. Sync loop with `selfHeal`: two writers. Find the other with
   `kubectl get <kind> <name> -o yaml --show-managed-fields`.

## Stuck `Progressing` or sync stuck `Running`

- A wave waits for every resource to be `Healthy`. Find the unhealthy one:
  `argocd app resources <app>` or the UI tree.
- Ingress without `status.loadBalancer`, `LoadBalancer` Service without an
  address, `OnDelete` StatefulSet or DaemonSet: fix or override the health check.
- Hook Job never completes: injected sidecar ([istio](istio.md)),
  `ttlSecondsAfterFinished` removing the Job early, or pod scheduling.
- Escapes: `argocd app terminate-op <app>` (mutating); per resource
  `SkipHealthCheck=true` (3.7+).

## Automated sync does not happen

- Status must be `OutOfSync`, without an error condition.
- Same SHA and parameters already attempted: push a new commit or sync manually.
- Sync window active: `argocd proj windows list <project>`.
- `automated.enabled: false`, or `RollingSync` disabled autosync.
- 3.7+ `AutoSyncPausedWarning` after a rollback: push the resume trailer.
- Prune skipped: `automated.prune` is off, or `Prune=false` / `Prune=confirm`.
- Empty target with prune: blocked unless `allowEmpty: true` (keep it off).

## Sync errors

| Message or effect | Fix |
| --- | --- |
| `metadata.annotations: Too long` | `ServerSideApply=true` |
| `the server could not find the requested resource` | CRD installed elsewhere: `SkipDryRunOnMissingResource=true`; else order CRD in an earlier wave |
| Immutable field (Job template, selector) | Hook with `BeforeHookCreation`, or `Force=true,Replace=true` (destructive) |
| `field not declared in schema` | Live object has fields the CRD no longer declares; see FAQ |
| `order in patch list ... $setElementOrder` | Duplicate list keys (often duplicate env names) |
| Resource "not permitted in project" | AppProject kind allow or deny lists |

## Controller, repo-server, UI

- Controller OOM or slow: exclude noisy kinds (`resource.exclusions`), shard,
  set `GOMEMLIMIT` ([scaling-monitoring](scaling-monitoring.md)).
- repo-server OOM or disk full: `--parallelismlimit`, more replicas, volume for
  `/tmp`, shallow clone.
- `invalid cookie, longer than max length 4093`: too many SSO groups.
- Redis: disposable; restarting it costs a cache rebuild, not data.
- Pod cannot read the Redis password: check Secret `argocd-redis`.

## Test configuration offline

```bash
argocd admin settings resource-overrides ignore-differences live.yaml --argocd-cm-path argocd-cm.yaml
argocd admin settings resource-overrides health live.yaml --argocd-cm-path argocd-cm.yaml
argocd admin settings resource-overrides list-actions live.yaml --argocd-cm-path argocd-cm.yaml
argocd admin settings rbac validate --policy-file policy.csv
argocd admin settings rbac can <role-or-subject> sync applications '<project>/<app>' --policy-file policy.csv
argocd admin cluster kubeconfig <server-url> /tmp/kubeconfig -n argocd   # writes credentials; delete after
```
