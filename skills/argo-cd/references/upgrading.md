# Upgrading

Upstream: `docs/operator-manual/upgrading/`,
`docs/operator-manual/tested-kubernetes-versions.md`. Read the notes at the
**target** tag. Checked 2026-12-29.

## Versions

| Minor | Latest checked | Bundled Helm | Tested Kubernetes |
| --- | --- | --- | --- |
| 3.4 | v3.4.19 | 3.19.4 | 1.32-1.35 |
| 3.5 | v3.5.13 | 4.2.1 | 1.33-1.36 |
| 3.6 | v3.6.7 | 4.3.3 | 1.34-1.37 |
| 3.7 | v3.7.0-rc1 (GA planned 2027-02-02) | 4.3.3 | see tag |

All bundle Kustomize 5.8.3. Upstream patches the three latest minors, so 3.4
leaves support when 3.7 ships. Patch releases should not break, but 3.6.6 moved
Helm to 4.3.3 (see below).

## Procedure

1. Read every note between current and target; skip no minor.
2. `argocd admin export` (contains credentials; protect it).
3. Render important charts with both Helm versions and compare.
4. Upgrade a non-production instance, then ring by ring.
5. Apply the full manifest set, not just images:

```bash
kubectl diff --server-side --force-conflicts -n argocd \
  -f https://raw.githubusercontent.com/argoproj/argo-cd/<tag>/manifests/ha/install.yaml   # preview
kubectl apply --server-side --force-conflicts -n argocd \
  -f https://raw.githubusercontent.com/argoproj/argo-cd/<tag>/manifests/ha/install.yaml   # mutating
```

Server-side apply is required (CRD size). Overlay patches are safer than editing
the upstream file. 6. Verify versions, app sync and health counts, controller
queue and repo-server errors. Rollback is re-applying the previous tag; CRDs and
cache formats are meant to tolerate it, but test it.

## 3.3 to 3.4

- Cluster version is now `vMajor.Minor.Patch`. ApplicationSet cluster selectors on
  `argocd.argoproj.io/kubernetes-version` must use the full form (also 3.3.3+).
- App health is `Missing` only when all resources are missing. Automation that
  used health to detect missing objects should use `OutOfSync`.
- gRPC DNS TXT service config lookups off by default
  (`controller.grpc.enable.txt.service.config`).
- Dex 2.45.0: connector failures no longer block startup by default.

## 3.4 to 3.5

- Helm 3 to Helm 4: rendering differences (notably `null` coalescing) can turn
  apps `OutOfSync`; `spec.source.helm.version: v3` is ignored.
- Plain-HTTP OCI registries need `insecureOCIForceHttp: "true"` on the
  repository, including chart dependency registries.
- UI extensions need rebuilding (React 19); custom CSS app classes are prefixed
  `user-app-`.
- Event-list gRPC types changed (REST unaffected).
- Impersonation now covers server operations: extend tenant RBAC.
- SSH repos without credentials use `argocd-ssh-known-hosts-cm`.
- `signatureKeys` deprecated for `sourceIntegrity`.
- `--repo-server-strict-tls` deprecated for `--repo-server-ca-cert-path`.
- New: repo-server mTLS; source hydrator beta.

## 3.5 to 3.6

- 3.6.6+: Helm 4.3.3 rejects chart JSON schemas with external `$ref`
  (stopgap `helm.skipSchemaValidation`).
- `ServerSideApply=true` now implies server-side diff (more API load; validating
  webhooks run at diff time). Opt out with `ServerSideDiff=false`.
- Resources filtered by `resource.selectors` are no longer applied or pruned.
- `ARGOCD_REPO_OTLP_HEADERS` renamed `ARGOCD_REPO_SERVER_OTLP_HEADERS`;
  `otlp.insecure` now alone decides TLS; sampling is parent-based.
- `app diff --local --server-side-generate` now uploads `*.tpl` and `Chart.lock`.
- Progressive sync waits for all apps to refresh first.
- GitOps Promoter resources report `Healthy` during promotion.
- Health event messages gained a `(Caused by ...)` suffix.

## 3.6 to 3.7 (release candidate; re-check at GA)

- Kustomize patches that set cluster cache env vars with `value` now clash with
  the manifests' `valueFrom` and block the controller update: move them to
  `argocd-cmd-params-cm` keys (`controller.cluster.cache.*`) first.
- `HEAD` follows the default branch even if a branch is literally named `HEAD`.
- Source integrity GPG `strict` needs a full clone (no `depth`).
- Webhook events are rejected for providers with no secret configured.
- AWS CodeCommit using the pod's IAM identity changed; read the note.
- Bundled Teams notification templates use Teams Workflows.
- ApplicationSet webhook: payload limit and response codes now match the API
  server.
- Source hydrator re-hydrates when an app or its hydrator config changes.

## From 2.x

3.0 changed defaults that bite: annotation tracking, fine-grained RBAC and more.
Read `upgrading/2.14-3.0.md` and then each following note.

## Helm chart installs

For `argoproj/argo-helm`, also read the chart's README upgrade section; chart
major versions change values independently of Argo CD.
