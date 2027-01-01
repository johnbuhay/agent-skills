# Architecture

Upstream: `docs/operator-manual/architecture.md`, `docs/core_concepts.md`,
`docs/operator-manual/core.md`.

## Components

| Workload | Kind | Notes |
| --- | --- | --- |
| `argocd-application-controller` | StatefulSet | Reconcile and sync queues; cluster cache via watches; sharded by cluster |
| `argocd-repo-server` | Deployment | Git/Helm/OCI fetch, manifest generation, plugin sidecars |
| `argocd-server` | Deployment | gRPC and REST on port 8080, UI, RBAC, SSO, `/api/webhook` |
| `argocd-applicationset-controller` | Deployment | Runs generators, writes Applications |
| `argocd-notifications-controller` | Deployment | Triggers and templates (library: `argoproj/notifications-engine`) |
| `argocd-redis` / redis-ha | Deployment / StatefulSet | Cache of manifests and app trees |
| `argocd-dex-server` | Deployment | Optional SSO broker |
| `argocd-commit-server` | Deployment | Pushes hydrated manifests (source hydrator) |

## Reconcile path

1. A refresh is triggered: polling (`timeout.reconciliation` 120s plus up to 60s
   jitter), a Git webhook, a watched live resource change, or a request.
2. repo-server resolves the revision and renders manifests (cached by commit SHA
   and source settings, 24h by default, `--repo-cache-expiration`).
3. The controller diffs rendered against cached live state and computes health.
4. If automated sync is on and the app is `OutOfSync`, it starts an operation.

Automated sync runs once per commit SHA and parameters. A failed attempt for the
same pair is not retried (beyond the `retry` policy); `selfHeal: true` re-syncs
live drift.

## Configuration objects

| Object | Holds |
| --- | --- |
| `argocd-cm` | URL, SSO, accounts, tracking, resource customizations, exclusions |
| `argocd-cmd-params-cm` | Component flags (restart the component after changing) |
| `argocd-rbac-cm` | Global RBAC |
| `argocd-secret` | Server signature key, admin password hash, webhook secrets |
| Secrets labelled `argocd.argoproj.io/secret-type` | `cluster`, `repository`, `repo-creds`, `repository-write` |
| `argocd-notifications-cm` / `-secret` | Notification services, templates, triggers |

## Resource tracking

`application.resourceTrackingMethod` in `argocd-cm`:

| Value | How ownership is recorded |
| --- | --- |
| `annotation` (default since 3.0) | `argocd.argoproj.io/tracking-id: <app>:<group>/<kind>:<ns>/<name>` |
| `annotation+label` | Annotation for tracking; `app.kubernetes.io/instance` label informational only |
| `label` | `app.kubernetes.io/instance` (63-character limit; collides with Helm charts) |

- A tracking id that does not reference its own object is ignored, so copied
  objects are not pruned.
- Two Argo CD instances managing one cluster need distinct `installationID`
  values in `argocd-cm`.
- Changing the method needs a re-sync of every app.
- Do not hand-add tracking metadata to adopt objects; sync them instead.

## Install shapes

| Manifest | Use |
| --- | --- |
| `manifests/install.yaml` | Cluster-wide, single replica |
| `manifests/ha/install.yaml` | Cluster-wide HA; needs at least 3 nodes; no IPv6-only support |
| `*namespace-install.yaml` | Namespace-scoped; CRDs applied separately; cannot use apps-in-any-namespace |
| `core-install.yaml` | No API server or UI; use `argocd --core` |
| `*-with-hydrator.yaml` | Adds commit-server |

The `argoproj/argo-helm` chart is a community packaging with its own values and
version numbers; map chart version to app version before upgrading.

## Applications in other namespaces

Both must be true: the namespace is in `application.namespaces`
(`argocd-cmd-params-cm`, restart server and controller) **and** in the project's
`spec.sourceNamespaces`. The server also needs extra RBAC
(`examples/k8s-rbac/argocd-server-applications/`). Never add tenant namespaces to
the `default` project's `sourceNamespaces`. An ApplicationSet cannot create
Applications in a different namespace from its own.

Anyone who can write Applications in the `argocd` namespace is effectively an
Argo CD administrator.
