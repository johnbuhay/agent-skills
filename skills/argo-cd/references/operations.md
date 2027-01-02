# Operations

Upstream: `docs/user-guide/commands/`, `docs/operator-manual/disaster_recovery.md`,
`docs/operator-manual/notifications/`.

Commands marked **(M)** mutate; **(D)** can destroy workloads or configuration.

## Inspect (read-only)

```bash
argocd app list -o wide
argocd app get <app> --show-operation
argocd app diff <app> --server-side-diff
argocd app manifests <app>                 # rendered desired state
argocd app resources <app> --orphaned
argocd app logs <app> --kind Deployment --name <name>
argocd appset list ; argocd appset get <appset>
argocd proj get <project> ; argocd proj windows list <project>
argocd cluster list ; argocd repo list
argocd account can-i sync applications '<project>/<app>'
```

`argocd --core <cmd>` talks to Kubernetes directly with your kubeconfig and
bypasses Argo CD RBAC. `--grpc-web` helps behind proxies without HTTP/2.

## Sync and roll back

```bash
argocd app sync <app> --preview-changes                  # shows diff, asks first
argocd app sync <app> --dry-run                          # no changes applied
argocd app sync <app> --resource apps:Deployment:<name>  # (M) selective; hooks do not run
argocd app sync <app> --prune                            # (D) deletes objects not in Git
argocd app sync <app> --force --replace                  # (D) delete/recreate or replace
argocd app terminate-op <app>                            # (M) does not stop Jobs already started
argocd app rollback <app> <history-id>                   # (M)
```

Rollback is refused while automated sync is on (3.7+ can allow it with
`syncPolicy.automated.rollbackAware`; automated sync then pauses until a commit
carries the printed `Argocd-Resume:` trailer). The durable rollback is a Git
revert. Rolling back redeploys an old revision; it does not undo database or
other external hook effects.

## Pause reconciliation or sync

| Goal | Method |
| --- | --- |
| Stop automatic sync, standalone app | `syncPolicy.automated.enabled: false` **(M)** |
| Stop automatic sync, ApplicationSet app | Change the template, or allow the override with `ignoreApplicationDifferences` on `/spec/syncPolicy` |
| Freeze a set of apps | `deny` sync window on the AppProject **(M)** |
| Stop reconciling one app (alpha) | annotation `argocd.argoproj.io/skip-reconcile: "true"` **(M)** |
| Stop reconciling a cluster | same annotation on the cluster Secret **(M)** |

## Deletion

```bash
argocd app delete <app> --cascade=false      # (M) removes the Application, keeps resources
argocd app delete <app>                      # (D) cascade is the default
kubectl -n argocd delete appset <name> --cascade=orphan   # (M) keeps Applications
```

- `kubectl delete application` cascades only if the finalizer
  `resources-finalizer.argocd.argoproj.io` (foreground) or `.../background` is set.
- Orphaned Applications keep their finalizer: deleting one later still removes
  its resources.
- Stuck deleting: read `.status.conditions` (`DeletionError`), check PreDelete and
  PostDelete hooks and `Delete=confirm`. Removing finalizers **(D)** orphans
  resources and skips cleanup; do it last.
- `Prune=confirm` / `Delete=confirm` are approved in the UI or with annotation
  `argocd.argoproj.io/deletion-approved: <ISO timestamp>` on the Application.

## Disaster recovery

```bash
argocd admin export -n argocd > backup.yaml                 # read-only
argocd admin export -n argocd --strip-status > clean.yaml   # 3.6+
argocd admin import -n argocd --dry-run - < backup.yaml     # preview
argocd admin import -n argocd - < backup.yaml               # (M)
argocd admin import -n argocd --prune - < backup.yaml       # (D) deletes what is not in the backup
```

- The export contains cluster and repository credentials. Encrypt it, restrict
  it, never commit it.
- Use an `argocd` binary of the same version as the server.
- `export` against the wrong namespace succeeds with little content; check the
  output. Add `--application-namespaces` / `--applicationset-namespaces` if used.
- Restore order for a rebuild: same Argo CD version and CRDs, then import.
  Stop or scale down the old controller first so two instances never sync the
  same clusters. `--stop-operation` cancels in-flight operations on import.
- Git holds manifests; if all Argo CD config is declarative, rebuild from Git
  and restore only Secrets from your secret manager.
- Rehearse: import with `--dry-run` into a scratch cluster.

## Notifications

Services, templates and triggers live in `argocd-notifications-cm`; tokens in
`argocd-notifications-secret`, referenced as `$key`. Catalog:
`notifications_catalog/install.yaml` (take it from your release tag).

```yaml
metadata:
  annotations:
    # notifications.argoproj.io/subscribe.<trigger>.<service>: <recipients;...>
    notifications.argoproj.io/subscribe.on-sync-failed.slack: deploy-alerts
    notifications.argoproj.io/subscribe.on-health-degraded.slack: deploy-alerts
```

Put the annotation on an Application or AppProject, or set global
`subscriptions` (with optional `selector`) in the ConfigMap. Catalog triggers:
`on-created`, `on-deleted`, `on-deployed`, `on-health-degraded`,
`on-sync-failed`, `on-sync-running`, `on-sync-status-unknown`,
`on-sync-succeeded`.

```bash
argocd admin notifications trigger get
argocd admin notifications template get
argocd admin notifications template notify app-sync-succeeded <app> --recipient slack:<channel>  # sends a real message
```

Debug: controller logs, `argocd_notifications_deliveries_total`, the
`notified.notifications.argoproj.io` annotation (delivery state), and
`docs/operator-manual/notifications/troubleshooting.md`.

## Health of Argo CD itself

```bash
kubectl -n argocd get deploy,sts,pods
argocd admin settings validate --argocd-cm-path argocd-cm.yaml   # before applying config
argocd admin cluster stats -n argocd        # shard and resource counts
```

Changing `argocd-cmd-params-cm` needs a restart, for example
`kubectl -n argocd rollout restart deploy/argocd-repo-server` **(M)**.
