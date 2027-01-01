# Delivery strategies

Upstream: `docs/operator-manual/cluster-bootstrapping.md`,
`docs/user-guide/best_practices.md`, `source-hydrator.md`.

## App-of-apps or ApplicationSet

| | App-of-apps | ApplicationSet |
| --- | --- | --- |
| Child definition | Explicit YAML or a Helm chart | Generated from data |
| Best for | Bootstrap with a few ordered pieces | Fleets: per cluster, region, team, PR |
| Ordering | Sync waves (needs the Application health check) | RollingSync steps |
| Per-child exceptions | Easy | Labels, `merge`, `templatePatch` |
| Risk | Parent repo writers can use any project | Generator data can create or delete many apps |

Common combination: one root Application installs projects and
ApplicationSets; ApplicationSets create the workload apps.

To let operators toggle a child's autosync without the parent reverting it,
ignore `/spec/syncPolicy/automated` for `argoproj.io/Application` on the parent
and add `RespectIgnoreDifferences=true`.

## Repository layout

Keep deployment configuration in a different repository from application code,
so config changes do not rebuild and access differs.

```text
platform-config/
  bootstrap/            # root app, AppProjects, ApplicationSets
  addons/<name>/        # base/ and overlays/<env>/<region>/
  apps/<team>/<name>/   # base/ and overlays/<env>/<region>/
  clusters/             # cluster labels and per-cluster values
```

- Prefer directories per environment on one branch over long-lived environment
  branches that are merged into each other.
- Pin chart versions, remote bases and image tags or digests.
- Split very large monorepos, or use manifest-generate-paths and webhooks.
- Leave fields managed elsewhere (such as `replicas` under HPA) out of Git.

## Promotion

| Model | How a release moves | Trade-off |
| --- | --- | --- |
| Overlay per env | PR changes the next env's image or version | Simple, auditable |
| Tag or SHA per env | Env's `targetRevision` changes | Whole repo moves together |
| Chart version per env | Env pins a new chart version | Needs chart publishing |
| Rendered branches (hydrator) | Hydrated output is promoted by PR | Reviewable final YAML; more moving parts |

Across regions, roll out in rings (canary cluster, one region, the rest) using
RollingSync labels or separate PRs per ring, with a health or smoke gate between.

A separate project, GitOps Promoter, automates PR-based promotion on top of
hydrated branches.

## Source hydrator

Beta since 3.5.0 (alpha in 3.4); off by default. It renders the "dry" source and
commits plain YAML to a branch, then syncs from there.

Enable: `hydrator.enabled: "true"` in `argocd-cmd-params-cm`, run the
commit-server (`*-with-hydrator.yaml`), restart server and controller. Pushing
needs a separate Secret labelled
`argocd.argoproj.io/secret-type: repository-write`.

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: guestbook-prod
  namespace: argocd
spec:
  project: team-a
  destination:
    server: https://kubernetes.default.svc
    namespace: guestbook
  sourceHydrator:
    drySource:
      repoURL: https://github.com/example-org/config.git
      targetRevision: main
      path: apps/guestbook/overlays/prod
    syncSource:
      targetBranch: env/prod
      path: apps/guestbook          # must not be the repo root
    hydrateTo:
      targetBranch: env/prod-next   # PR from here to env/prod promotes
```

Watch for:

- Push credentials are powerful: scope them to the config repo and protect the
  branches Argo CD syncs from.
- Stale files in the output path are not removed; deleted or moved apps leave
  directories behind.
- Apps sharing repo, revision and branch are hydrated in one commit; one failure
  affects the group.
- Rendering must be deterministic (no random values, no unpinned remotes).
- Never render secrets into Git.
- Failures: `.status.sourceHydrator`, `argocd_app_info{hydrator_status="Failed"}`;
  force with annotation `argocd.argoproj.io/hydrate` (mutating).

## CI integration

CI should build, then write the new version to the config repo and open a PR.
If CI must talk to Argo CD, use a project role token limited to `get` and `sync`
on specific apps, then `argocd app wait <app> --health --timeout 600`. Do not use
`admin`, and do not set parameter overrides from CI: they bypass Git.
