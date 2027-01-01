# Operations

Commands use Helm 4. On Helm 3, `--rollback-on-failure` is `--atomic`.

## Render and diff before every upgrade (read-only)

```bash
NS=argocd REL=argocd NEW=10.20.14
helm list -n $NS                                   # current chart version
helm get values $REL -n $NS -o yaml > live-values.yaml   # may contain secrets; do not commit
helm show values argo/argo-cd --version <old> > old.yaml
helm show values argo/argo-cd --version $NEW  > new.yaml
diff -u old.yaml new.yaml                          # renamed or removed keys

helm template $REL argo/argo-cd -n $NS --version $NEW -f values.yaml \
  --kube-version <cluster-version> --api-versions monitoring.coreos.com/v1 --is-upgrade > new-render.yaml
helm get manifest $REL -n $NS > old-render.yaml    # excludes hooks
diff -u old-render.yaml new-render.yaml

helm upgrade $REL argo/argo-cd -n $NS --version $NEW -f values.yaml --dry-run=server --hide-secret
```

With the third-party `helm-diff` plugin (databus23/helm-diff):

```bash
helm diff upgrade $REL argo/argo-cd -n $NS --version $NEW -f values.yaml --three-way-merge --suppress-secrets
```

`--three-way-merge` also shows live drift. In its default mode it may dry-run patches on the API server, which needs patch permission; `--three-way-merge-mode client` needs read only.

What to look for in a diff:

- Changed `selector.matchLabels` (immutable, upgrade fails).
- Any removed CRD, or a removed `helm.sh/resource-policy: keep`.
- Pod template changes, which roll pods. Check PDBs and capacity.
- New or removed NetworkPolicy, ServiceAccount or RBAC.
- Values you set that no longer change the output (renamed keys are ignored silently).
- argo-workflows with `crds.full=true`: CRD changes are not in the diff because a hook Job applies them.

## Upgrade (mutating)

```bash
helm upgrade $REL argo/argo-cd -n $NS --version $NEW -f values.yaml \
  --rollback-on-failure --timeout 10m
```

Multi-region fleets: upgrade one non-critical cluster, soak, then roll wave by wave. Keep chart version pinned per wave.

## Rollback (mutating)

```bash
helm history $REL -n $NS
helm rollback $REL <revision> -n $NS
```

Rollback restores templated CRDs to the older schema, which can drop newer fields on stored objects. It does not revert CRDs applied by the Workflows hook Job, or data-format changes (see argo-events 2.5.0 in `upgrading.md`). Read the upstream app's upgrade notes before rolling back across an app minor.

## When Argo CD manages these charts

- CRD size: argo-cd CRDs default to `argocd.argoproj.io/sync-options: ServerSideApply=true`. Set the same on other large CRDs (`crds.annotations`).
- Argo CD renders with `helm template`, so declare API versions if ServiceMonitors are missing.
- argo-workflows hook Job runs as a PreSync hook.
- Put a bcrypt admin password under `helm.values`, not `helm.parameters` (parameters undergo `$` substitution).

## Uninstall (destructive)

```bash
helm uninstall <release> -n <ns> --dry-run
helm uninstall <release> -n <ns>
```

With keep enabled, CRDs and CRs stay. Before removing Argo CD, decide what happens to Applications with finalizers: once the controller is gone they cannot finish deleting. Delete or de-finalize them first, deliberately.

## Adopting CRDs that were installed outside Helm (mutating)

```bash
kubectl label --overwrite crd <crd> app.kubernetes.io/managed-by=Helm
kubectl annotate --overwrite crd <crd> meta.helm.sh/release-namespace=<ns> meta.helm.sh/release-name=<release>
```

Alternatively `helm upgrade --take-ownership` skips the ownership annotation check for all resources in the release.

## Rotate the Argo CD Redis password (mutating, brief disruption)

Delete Secret `argocd-redis`, run `helm upgrade` so the hook recreates it, restart Redis (`deployment/argocd-redis`, or `deployment/argocd-redis-ha-haproxy` and `statefulset/argocd-redis-ha-server`), then `argocd-server`, `argocd-repo-server` and `statefulset/argocd-application-controller`.
