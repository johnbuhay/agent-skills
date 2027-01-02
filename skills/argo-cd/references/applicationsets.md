# ApplicationSets

Upstream: `docs/operator-manual/applicationset/`.

## Generators

| Generator | Source of parameters | Notes |
| --- | --- | --- |
| `list` | Inline elements | |
| `clusters` | Cluster Secrets (`name`, `nameNormalized`, `server`, `project`, `metadata.labels.*`) | The local cluster is matched only by an unfiltered selector unless it has a Secret |
| `git` directories / files | Repo paths or JSON/YAML files (`.path.path`, `.path.basename`, `.path.segments`) | Polls every 3m; webhooks supported |
| `matrix` | Product of exactly two child generators | Consumer after producer; nests once |
| `merge` | Base overridden by others on `mergeKeys` | Nests once; no nested-key merge with `goTemplate` |
| `scmProvider` | Repos in an org (GitHub, GitLab, Gitea, Bitbucket, Azure DevOps, AWS CodeCommit alpha) | |
| `pullRequest` | Open PRs/MRs | Polls every 30m; preview envs |
| `clusterDecisionResource` | Status of a custom resource | |
| `plugin` | HTTP POST to your service | Polls every 30m |
| `oci` | Directories or files in an OCI artifact | 3.6+ |

Every generator supports `selector` (post-filter) and most accept `values`.
`requeueAfterSeconds` changes polling.

## Cluster fan-out

```yaml
apiVersion: argoproj.io/v1alpha1
kind: ApplicationSet
metadata:
  name: addons
  namespace: argocd
spec:
  goTemplate: true
  goTemplateOptions: ["missingkey=error"]
  generators:
    - matrix:
        generators:
          - git:
              repoURL: https://github.com/example-org/platform.git
              revision: main
              directories:
                - path: addons/*
          - clusters:
              selector:
                matchLabels:
                  role: workload
  syncPolicy:
    preserveResourcesOnDeletion: true
  template:
    metadata:
      name: '{{.path.basename}}-{{.nameNormalized}}'
      labels:
        wave: '{{index .metadata.labels "wave"}}'
    spec:
      project: platform
      source:
        repoURL: https://github.com/example-org/platform.git
        targetRevision: main
        path: '{{.path.path}}'
      destination:
        server: '{{.server}}'
        namespace: '{{.path.basename}}'
```

`templatePatch` (needs `goTemplate`) patches non-string fields such as
`syncPolicy` conditionally. Only feed it trusted parameters.

## Progressive syncs (RollingSync)

Enable with `applicationsetcontroller.enable.progressive.syncs: "true"` in
`argocd-cmd-params-cm` (or `--enable-progressive-syncs`).

```yaml
spec:
  strategy:
    type: RollingSync
    deletionOrder: Reverse        # or AllAtOnce (default)
    rollingSync:
      steps:
        - matchExpressions:
            - {key: wave, operator: In, values: [canary]}
        - matchExpressions:
            - {key: wave, operator: In, values: [primary]}
          maxUpdate: 25%
```

- Autosync is forced off on generated apps; the controller triggers syncs, so
  sync windows apply.
- Each step waits for `Healthy`. Health comes from resources, so weak health
  checks mean a weak gate. Add PostSync hooks or analysis for real verification.
- Apps matching no step are never synced automatically.
- `maxUpdate: 0` is a manual gate. Negative values update one at a time (3.7
  reports `InvalidRolloutConfig`).
- It orders Applications, not traffic. For canaries within a cluster use Argo
  Rollouts.
- Metrics (3.6+): `argocd_appset_progressive_sync_app_status`,
  `..._syncs_triggered_total`, `..._detection_to_trigger_seconds`.

## Protect against mass deletion

| Control | Effect |
| --- | --- |
| `syncPolicy.preserveResourcesOnDeletion: true` | No resources finalizer on generated apps |
| `syncPolicy.applicationsSync: create-only \| create-update \| create-delete \| sync` | Limits writes; needs no conflicting controller `--policy`; override needs `applicationsetcontroller.enable.policy.override` |
| `--dryrun` on the controller | No writes at all |
| `kubectl delete appset <n> --cascade=orphan` | Keeps Applications (which keep their finalizers) |

`create-update` does not stop ownerReference garbage collection when the
ApplicationSet itself is deleted.

`ignoreApplicationDifferences` lets fields be changed by hand. Lists are
replaced whole (merge patch), so ignoring one item in `sources` is unreliable.
`preservedFields` keeps extra annotations and labels.

## Preview changes

```bash
argocd appset generate appset.yaml                         # render Applications
argocd appset create --dry-run appset.yaml -o json | jq -r '.status.resources[].name'
```

Compare the list with what exists before applying a generator or selector
change: a renamed template or narrowed selector deletes apps.

## Security

Only administrators may create or edit ApplicationSets. Never template `project`
from data that non-admins control. SCM and pull-request generators can send
tokens to a chosen API URL: restrict with
`applicationsetcontroller.allowed.scm.providers`, or turn them off with
`applicationsetcontroller.enable.scm.providers: "false"`. PR generators deploying
unreviewed branch content are remote code execution in the target cluster;
filter and isolate them.

Debug: controller logs (`applicationsetcontroller.log.level: debug` logs the
patches) and `.status.conditions` on the ApplicationSet.
