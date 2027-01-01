# Chart catalog

Versions as of 2026-12-29.

| Chart | Version | appVersion | Deploys | CRD values |
|---|---|---|---|---|
| argo-cd | 10.20.14 | v3.6.7 | Argo CD. Kubernetes >=1.25. Optional `redis-ha` subchart 4.38.0 | `crds.install`, `crds.keep` |
| argo-rollouts | 2.44.2 | v1.11.0 | Controller, optional dashboard | `installCRDs`, `keepCRDs` |
| argo-workflows | 2.0.23 | v4.1.8 | Workflow controller, Argo Server | `crds.install`, `crds.keep`, `crds.full` |
| argo-events | 2.5.1 | v1.9.14 | Controller manager, optional webhook. No EventBus | `crds.install`, `crds.keep` |
| argocd-apps | 2.0.10 | none | Application, AppProject, ApplicationSet objects only | none (needs Argo CD CRDs) |
| argocd-image-updater | 1.5.4 | v1.5.1 | Image updater controller, `ImageUpdater` CRD | `crds.install`, `crds.keep` |

## Sources

```bash
helm repo add argo https://argoproj.github.io/argo-helm
helm repo update argo
helm search repo argo --versions | head
# or OCI, no repo add
helm show chart  oci://ghcr.io/argoproj/argo-helm/argo-cd --version 10.20.14
helm show values oci://ghcr.io/argoproj/argo-helm/argo-cd --version 10.20.14 > defaults.yaml
```

## Install (mutating)

`helm upgrade --install` is used for both first install and upgrade.

```bash
helm upgrade --install argocd argo/argo-cd -n argocd --create-namespace --version 10.20.14 -f values.yaml
helm upgrade --install argo-rollouts argo/argo-rollouts -n argo-rollouts --create-namespace --version 2.44.2 -f values.yaml
helm upgrade --install argo-workflows argo/argo-workflows -n argo --create-namespace --version 2.0.23 -f values.yaml
helm upgrade --install argo-events argo/argo-events -n argo-events --create-namespace --version 2.5.1 -f values.yaml
helm upgrade --install argocd-apps argo/argocd-apps -n argocd --version 2.0.10 -f apps.yaml
helm upgrade --install argocd-image-updater argo/argocd-image-updater -n argocd --version 1.5.4 -f values.yaml
```

## Per-chart notes

### argo-cd
- Admin password: `kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath="{.data.password}" | base64 -d`. Delete that Secret after first login.
- A `pre-install,pre-upgrade` hook Job (`redisSecretInit`) creates the `argocd-redis` auth Secret. It is skipped when `externalRedis.host` is set.
- Headless "Core" install: `server.enabled`, `dex.enabled`, `notifications.enabled` all false. Switching an existing release deletes the server Deployment, Services, Ingress/routes and certificates.

### argo-rollouts
- Dashboard is off. `dashboard.enabled=true`, then `kubectl port-forward service/argo-rollouts-dashboard 31000:3100 -n <ns>`.
- `clusterInstall=false` runs namespaced without cluster RBAC.

### argo-workflows
- Release in namespace `argo` to match CLI defaults.
- Workflow pods need RBAC to write `workflowtaskresults`. Set `workflow.serviceAccount.create=true` and list namespaces in `controller.workflowNamespaces` (default `[default]`), then submit with `--serviceaccount argo-workflow`.

### argo-events
- Create an `EventBus` per namespace yourself (or via `extraObjects`), or EventSources and Sensors never connect.

### argocd-image-updater
- Must run in the same cluster as the `Application` objects. Installing into the Argo CD namespace is the simplest layout. A separate namespace needs extra RBAC (see the upstream installation docs).
