# Security

Upstream: `docs/security/`, `manifests/role/`, `manifests/base/`,
`manifests/dashboard-install/`.

## What the controller can do

The cluster install's ClusterRole includes: get, list, watch on **all Secrets and
ConfigMaps**; create and delete ReplicaSets and Jobs; patch Services, Ingresses and
Istio objects; evict and delete Pods. Treat the controller namespace as
privileged: restrict exec, pod creation and edits to `argo-rollouts-config`, which
can load arbitrary binaries as plugins. `--namespaced` with
`namespace-install.yaml` reduces the scope.

## Who can do what

The install aggregates into the built-in `view`, `edit` and `admin` ClusterRoles.
`edit` and `admin` get create, patch and delete on Rollouts, `rollouts/status`,
AnalysisRuns, Experiments, AnalysisTemplates and **ClusterAnalysisTemplates** (the
last only takes effect with a cluster-wide binding).

- `rollouts/status` write means abort and full promotion. Grant it deliberately.
- Restrict ClusterAnalysisTemplate writes: a shared gate that one team can weaken
  affects everyone.

## Analysis is an execution path

Whoever can create a Rollout, AnalysisRun or Experiment can make the controller:

- run a Job with any image and any ServiceAccount of the namespace (or of the
  namespace set by `ARGO_ROLLOUTS_ANALYSIS_JOB_NAMESPACE`);
- send HTTP requests from the controller's network position to any URL (`web`,
  `prometheus`), including headers built from referenced Secrets;
- use the controller's cloud identity for CloudWatch, or SigV4 signing when the
  address contains `aps-workspaces` (a substring check, not a host allow-list).

Mitigate with admission policy (allowed images, ServiceAccounts, providers and
URLs), egress NetworkPolicy or mesh egress rules on the controller, and a
least-privilege cloud role (query-only, specific workspaces).

## Secrets

- Use `valueFrom.secretKeyRef` args or provider secrets; never literal tokens in
  templates, queries or header values. Scope tokens narrowly.
- Avoid `insecure: true`.
- Shared secrets across namespaces (since v1.11):
  `--analysis-shared-secret-namespace NS`, args with `sharedSecret: true`. In the
  default `LabelFilter` mode only Secrets labelled
  `argo-rollouts.argoproj.io/shared-secret: "true"` are readable; `AllSecrets`
  exposes the namespace. Anyone who can create an AnalysisRun can exfiltrate every
  shared secret they can reference. Use a dedicated namespace, never the
  controller's.
- Self-service notifications let namespace users supply notification config;
  review egress implications before enabling.
- The Istio primary-cluster Secret is a kubeconfig for another cluster: minimal
  RBAC there, and protect and rotate it.

## Dashboard

No authentication of its own, and it can promote, abort and change images with its
ServiceAccount (the install grants patch on Rollouts and Deployments
cluster-wide). Prefer running `kubectl argo rollouts dashboard` locally. It binds
to `127.0.0.1` since v1.8.5 / v1.9.2 / v1.10.1; if you expose it, put an
authenticating proxy and NetworkPolicy in front.

## Supply chain

- Pin images and manifests by version or digest; avoid `latest` and
  `releases/latest/download` in production.
- Verify signatures and provenance:

```bash
cosign verify \
  --certificate-identity-regexp 'https://github.com/argoproj/argo-rollouts/.github/workflows/image-reuse.yaml@refs/tags/v' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  quay.io/argoproj/argo-rollouts:v1.11.0
```

  SLSA attestation and CLI asset checks: `docs/security/signed-release-assets.md`.
- Plugins run inside the controller with its privileges. Prefer baking them into
  an image or `file://` over download at start, always set `sha256`, and mirror
  them somewhere you control.

## Controller hardening

The shipped Deployment already runs as non-root, drops all capabilities, uses a
read-only root filesystem and RuntimeDefault seccomp. Keep that in overrides, add
resource requests and limits, and leave `--enable-pprof-address` unset.

## Reporting a vulnerability

Open a draft GitHub Security Advisory on the repository; do not file a public
issue.
