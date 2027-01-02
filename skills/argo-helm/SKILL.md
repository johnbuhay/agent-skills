---
name: argo-helm
description: "Community Helm charts from argoproj/argo-helm (argo-cd, argo-rollouts, argo-workflows, argo-events, argocd-apps, argocd-image-updater). Use when installing, upgrading, rendering or diffing these charts, writing values files (HA, CRD handling, ingress and Istio, IRSA, ServiceMonitor), crossing a chart major version, debugging a failed helm upgrade or uninstall of an Argo component, or contributing a chart change (change fragments, helm-docs, chart-testing)."
metadata:
  short_description: Install, configure and upgrade Argo components with Helm.
  category: Platform
---

# argo-helm

Checked 2026-12-29 against releases argo-cd-10.20.14, argo-rollouts-2.44.2, argo-workflows-2.0.23, argo-events-2.5.1, argocd-apps-2.0.10, argocd-image-updater-1.5.4 (repo main at 83cd425b). Recheck current versions with `helm search repo argo` or `gh api repos/argoproj/argo-helm/releases`.

## Scope

Handle Argo chart configuration here. When the agents are installed, use
`argo-operator`<!-- agent --> to diagnose unhealthy releases. For upstream chart patches,
`argo-developer`<!-- agent --> owns the change and can consult
`helm-cartography`<!-- optional-skill --> for template quality if installed.
Keep reviews and diagnosis read-only. Generic chart authoring belongs to
the Helm specialist when available.

## Mental model

- Community maintained. Only the latest chart and upstream app versions get fixes.
- Chart version and appVersion move independently. A chart major means values or resources broke, not necessarily an app major.
- CRDs live in `templates/`, so `helm upgrade` updates them. They carry `helm.sh/resource-policy: keep` by default. Exception: argo-workflows full CRDs are applied by a hook Job and are not part of the release.
- Value names differ per chart (argo-rollouts uses `installCRDs`/`keepCRDs`, the others `crds.install`/`crds.keep`).
- Helm silently ignores unknown values keys. A typo or a removed key renders without error.

## Decision rules

| Question | Rule |
|---|---|
| Which version to install | Pin `--version`. Never upgrade unpinned |
| `--reuse-values` on upgrade | Avoid across chart versions. Keep values in git and pass `-f` |
| Render offline or in a GitOps tool | Pass `--api-versions monitoring.coreos.com/v1` and `--kube-version`, or ServiceMonitors and PrometheusRules vanish |
| CRDs managed by the chart or outside | One owner only. If outside, set install to false and upgrade CRDs before the app |
| Crossing chart majors | Read each major's notes in `references/upgrading.md`, then diff |

## Safe triage (read-only first)

```bash
helm list -A --filter 'argo'
helm history <release> -n <ns>
helm get values <release> -n <ns>          # user-supplied values; output may contain secrets
helm get manifest <release> -n <ns>        # includes Secrets
kubectl get deploy,sts,po,job -n <ns>
kubectl get events -n <ns> --sort-by=.lastTimestamp
kubectl get crd -o name | grep argoproj.io
kubectl get crd applications.argoproj.io -o jsonpath='{.metadata.annotations.helm\.sh/resource-policy}'
```

Then render and diff (`references/operations.md`). Mutate only after reading the diff.

## Destructive operations (confirm first)

- `kubectl delete crd <name>.argoproj.io` deletes every custom resource of that kind in the cluster.
- `helm uninstall <release>` removes the controllers. With CRD keep set to false it also removes the CRDs and every CR.
- Removing an entry from argocd-apps values deletes that Application, AppProject or ApplicationSet. A resources finalizer cascades to the workloads.
- `helm upgrade --force-replace` / `--force-conflicts` override live objects.

## Best practices

- One release per component, one namespace each, values per environment in git.
- Enable HA, PDBs, resources and ServiceMonitors explicitly. Defaults are single replica (argo-rollouts controller: 2) with metrics off.
- Do not put secrets in values. Reference existing Secrets or use an external secrets tool.
- Verify chart provenance (`helm pull --verify`, see `references/security.md`).

## References

| File | Contents |
|---|---|
| [charts.md](references/charts.md) | Chart catalog, install per chart |
| [operations.md](references/operations.md) | Render, diff, upgrade, rollback, uninstall |
| [authoring.md](references/authoring.md) | Values patterns: HA, CRDs, ingress, Istio, metrics, argocd-apps |
| [security.md](references/security.md) | IRSA, auth defaults, RBAC, network policy, provenance |
| [upgrading.md](references/upgrading.md) | Breaking changes across chart majors |
| [troubleshooting.md](references/troubleshooting.md) | Symptoms and fixes |
| [development.md](references/development.md) | Contributing: fragments, helm-docs, chart-testing, CI |
