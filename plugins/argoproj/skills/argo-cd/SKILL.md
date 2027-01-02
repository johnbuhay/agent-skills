---
name: argo-cd
description: "Argo CD (GitOps continuous delivery for Kubernetes) - operate, troubleshoot, author, secure, upgrade and contribute. Use for Application, AppProject and ApplicationSet manifests, generators and progressive syncs; OutOfSync, Unknown, Progressing or Degraded apps; sync options, waves, hooks, ignoreDifferences, Lua health checks; app-of-apps, repo layout, promotion, source hydrator; Helm, Kustomize and config management plugins; multi-cluster and EKS auth; RBAC, SSO and secrets; HA, sharding, performance, metrics, alerts, notifications; disaster recovery, version upgrades; Istio interactions; and working on the argoproj/argo-cd source. Also use when a repo or cluster shows argoproj.io/v1alpha1 Application objects or argocd.argoproj.io annotations, even if Argo CD is not named."
metadata:
  short_description: Deploy Kubernetes applications with Argo CD and troubleshoot sync failures.
  category: Platform
---

# Argo CD

Checked 2026-12-29 against releases v3.4.19, v3.5.13, v3.6.7 (latest stable) and
v3.7.0-rc1, plus upstream `master` (3.8.0 dev, commit `afca940`). "3.7+" below
means the feature is not in 3.6.x. Check the running version first.

## Mental model

| Piece | Role |
| --- | --- |
| `Application` | One source (or `sources`, or `sourceHydrator`) rendered and compared with one destination cluster and namespace |
| `AppProject` | Guard rail: allowed repos, destinations, resource kinds, roles, sync windows |
| `ApplicationSet` | Generators plus a template that create and own many Applications |
| repo-server | Clones and renders (Helm, Kustomize, Jsonnet, directory, plugins). No target-cluster access |
| application-controller | Watches clusters, diffs, assesses health, syncs, owns `Application.status`. Sharded by cluster |
| argocd-server | API, UI, RBAC, SSO, Git webhooks |
| applicationset-controller, notifications-controller, redis (disposable cache), dex, commit-server (hydrator) | Supporting |

State lives in Kubernetes objects and Git. Redis can be rebuilt.

Two independent statuses: **sync** (does live match desired: `Synced`,
`OutOfSync`, `Unknown`) and **health** (is it working: `Healthy`, `Progressing`,
`Degraded`, `Suspended`, `Missing`, `Unknown`). `Unknown` sync usually means
Argo CD could not render or compare, not that the workload is broken.

## Decision rules

- Many similar apps (per cluster, region, env, team): ApplicationSet. A small,
  hand-curated bootstrap set with ordering: app-of-apps. Parent repo write access
  is admin-equivalent either way.
- Field owned by a controller (HPA replicas, rollout weights, webhook CA): remove
  it from Git if you can; else `ignoreDifferences` plus
  `RespectIgnoreDifferences=true`.
- Large objects or CRDs (262144-byte annotation limit): `ServerSideApply=true`.
- Never point production at `HEAD` of a shared repo without review controls.
  Promote by changing Git (path, tag or SHA), not by editing Applications.
- Secrets: create them on the destination cluster (External Secrets, CSI driver,
  Sealed Secrets), not during manifest generation.
- `ApplicationSet`-owned Applications are overwritten from the template. Change
  the ApplicationSet or Git, not the Application.

## Safe triage (read-only first)

```bash
argocd version                                  # client and server versions
argocd app get <app> --show-operation           # sync, health, conditions, last operation
argocd app diff <app>                           # exit code 1 means differences
argocd app resources <app>
argocd app history <app>
kubectl -n argocd get application <app> -o yaml # .status.conditions, .status.operationState
kubectl -n argocd get pods
kubectl -n argocd logs statefulset/argocd-application-controller --since=15m
kubectl -n argocd logs deploy/argocd-repo-server --since=15m
```

`--refresh` and `--hard-refresh` change no cluster workloads, but they annotate
the Application, discard caches (hard) and add repo-server load. With automated
sync on, a refresh that finds drift **starts a sync**.

Do not run without explicit approval: `app sync`, `app rollback`,
`app terminate-op`, `app delete`, `appset delete`, `cluster rm`, `admin import`,
resource actions, `patch-resource`, `delete-resource`. See
[operations](references/operations.md).

Before deleting anything Argo CD owns, check finalizers and ownership: deleting
an ApplicationSet deletes its Applications and, by default, their resources.

## Best practices

- One `AppProject` per tenant; lock down `default`.
- `goTemplate: true` with `goTemplateOptions: ["missingkey=error"]`.
- Hard-code `project` in ApplicationSet templates.
- `finalizers` on Applications only where cascade delete is intended.
- `Prune=confirm` / `Delete=confirm` on Namespaces, CRDs, PVCs.
- Git webhooks plus `argocd.argoproj.io/manifest-generate-paths` in monorepos.
- Declarative configuration of Argo CD itself (ConfigMaps labelled
  `app.kubernetes.io/part-of: argocd`), kept in Git.
- Upgrade one minor at a time, reading each upgrade note.

## References

| Need | File |
| --- | --- |
| Components, reconcile loop, tracking, namespaces | [architecture](references/architecture.md) |
| Day-2 commands, rollback, deletion, notifications, DR | [operations](references/operations.md) |
| Symptom to cause to fix | [troubleshooting](references/troubleshooting.md) |
| Application, AppProject, Helm, Kustomize, plugins | [authoring](references/authoring.md) |
| Sync options, waves, hooks, diffing, health, actions | [sync-diff-health](references/sync-diff-health.md) |
| Generators, progressive syncs, deletion safety | [applicationsets](references/applicationsets.md) |
| App-of-apps vs ApplicationSet, repo layout, promotion, hydrator | [delivery](references/delivery.md) |
| Cluster registration, EKS auth, multi-region | [multicluster](references/multicluster.md) |
| RBAC, SSO, project isolation, secrets | [security](references/security.md) |
| HA, sharding, tuning, metrics, alerts | [scaling-monitoring](references/scaling-monitoring.md) |
| Istio injection, weights, webhooks, exposing the server | [istio](references/istio.md) |
| Supported versions, breaking changes 3.4 to 3.7 | [upgrading](references/upgrading.md) |
| Repo layout, build, test, codegen, contributing | [development](references/development.md) |

Primary sources: `docs/` in `argoproj/argo-cd` at the tag you run, and the
[releases page](https://github.com/argoproj/argo-cd/releases).
