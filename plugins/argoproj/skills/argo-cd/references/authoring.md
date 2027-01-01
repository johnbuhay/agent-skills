# Authoring Application and AppProject

Upstream: `docs/operator-manual/application.yaml`, `project.yaml`,
`docs/user-guide/application-specification.md`, `helm.md`, `kustomize.md`,
`multiple_sources.md`. Examples use `argoproj/argocd-example-apps`.

## Application

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: guestbook
  namespace: argocd
  finalizers:
    - resources-finalizer.argocd.argoproj.io   # delete cascades to resources
  annotations:
    argocd.argoproj.io/manifest-generate-paths: .
spec:
  project: team-a
  source:
    repoURL: https://github.com/argoproj/argocd-example-apps.git
    targetRevision: refs/heads/master          # fully qualified refs resolve faster
    path: guestbook
  destination:
    name: in-cluster          # name OR server, never both
    namespace: guestbook
  syncPolicy:
    automated:
      prune: true
      selfHeal: true
      allowEmpty: false
    syncOptions:
      - CreateNamespace=true
      - PruneLast=true
    retry:
      limit: 5
      backoff:
        duration: 5s
        factor: 2
        maxDuration: 3m
  revisionHistoryLimit: 10
```

## AppProject

```yaml
apiVersion: argoproj.io/v1alpha1
kind: AppProject
metadata:
  name: team-a
  namespace: argocd
spec:
  sourceRepos:
    - https://github.com/example-org/team-a-*
  destinations:
    - server: https://kubernetes.default.svc
      namespace: team-a-*
  clusterResourceWhitelist: []      # cluster-scoped: allow list
  namespaceResourceBlacklist:       # namespaced: deny list
    - group: ''
      kind: ResourceQuota
  orphanedResources:
    warn: true
  roles:
    - name: deployer
      groups: [team-a-oncall]
      policies:
        - p, proj:team-a:deployer, applications, get, team-a/*, allow
        - p, proj:team-a:deployer, applications, sync, team-a/*, allow
  syncWindows:
    - kind: deny
      schedule: '0 22 * * *'
      duration: 1h
      applications: ['*-prod']
      manualSync: true              # manual sync still allowed
```

Glob rules in `sourceRepos`: `*` stays within one path segment, `**` crosses
segments; `!` entries deny. `https://github.com/org*/*` also admits
`org-evil`. Lock down `default` with empty `sourceRepos` and `destinations`.

Sync windows: a `deny` window beats an `allow`; any matching `allow` window
means syncs happen only inside one.

## Helm

```yaml
source:
  repoURL: https://kubernetes-sigs.github.io/metrics-server/
  chart: metrics-server
  targetRevision: <chart version>
  helm:
    releaseName: metrics-server
    valuesObject:
      replicas: 2
    ignoreMissingValueFiles: false
```

- Argo CD runs `helm template` and applies the result. There is no Helm release:
  `helm ls` and `helm rollback` do not apply.
- Precedence: `parameters` > `valuesObject` > `values` > `valueFiles` > chart
  defaults; later `valueFiles` win.
- `valueFiles` accept globs (`envs/*.yaml`, expanded in lexical order).
- Helm hooks are mapped to Argo CD phases; manifests with `helm test` hooks are
  skipped.
- Turn off schema validation only as a stopgap: `helm.skipSchemaValidation`.

Third-party chart with values from Git (multi-source):

```yaml
sources:
  - repoURL: https://prometheus-community.github.io/helm-charts
    chart: prometheus
    targetRevision: <chart version>
    helm:
      valueFiles:
        - $values/charts/prometheus/values.yaml
  - repoURL: https://github.com/example-org/values.git
    targetRevision: main
    ref: values
```

`sources` overrides `source`. It is for composing one app, not grouping many.
Duplicate objects: last source wins, with `RepeatedResourceWarning`.

## Kustomize

```yaml
source:
  repoURL: https://github.com/argoproj/argocd-example-apps.git
  targetRevision: master
  path: kustomize-guestbook
  kustomize:
    namePrefix: eu-
    images:
      - gcr.io/google-samples/gb-frontend:v5
    patches:
      - target: {kind: Deployment, name: kustomize-guestbook-ui}
        patch: |-
          - op: replace
            path: /spec/replicas
            value: 2
```

- Global flags: `kustomize.buildOptions` in `argocd-cm` (`--enable-helm` for
  `helmCharts`). Per-version: `kustomize.buildOptions.<version>`.
- Pin remote bases to a tag or SHA; unpinned bases change without a new commit,
  and the manifest cache hides it.

## Directory and Jsonnet

```yaml
source:
  path: manifests
  directory:
    recurse: true
    include: '*.yaml'
    exclude: 'test-*'
```

## Config management plugins

Plugins run as repo-server **sidecars** with entrypoint
`/var/run/argocd/argocd-cmp-server`, configured by a
`ConfigManagementPlugin` file at `/home/argocd/cmp-server/config/plugin.yaml`.
The old `argocd-cm` plugin style is gone.

```yaml
apiVersion: argoproj.io/v1alpha1
kind: ConfigManagementPlugin
metadata:
  name: envsubst
spec:
  version: v1.0
  generate:
    command: [sh, -c]
    args: ['for f in *.yaml; do echo "---"; envsubst < "$f"; done']
  discover:
    fileName: "./*.yaml"
```

- With `spec.version` set, reference it as `<name>-<version>`.
- stdout must be manifests only; log to stderr (shown to users, so no secrets).
- User env vars arrive prefixed `ARGOCD_ENV_`.
- Run as UID 999, do not share the repo-server `/tmp` volume.
- Plugin code runs with trust: review it like Argo CD itself.
