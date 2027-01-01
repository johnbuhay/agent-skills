# Upgrading (1.9 to 1.11)

Checked 2026-12-29 against `CHANGELOG.md` and release tags. Latest: v1.11.0; other
lines at v1.10.2 and v1.9.3. Re-read the release notes for your exact target.

## Tested Kubernetes versions (CI matrix at each tag)

| Release | Kubernetes |
| --- | --- |
| v1.9.0 | 1.31 to 1.34 |
| v1.10.0 | 1.32 to 1.34 |
| v1.11.0 | 1.34 to 1.37 |

Upgrade Rollouts with your EKS version in mind: v1.11 is not tested below 1.34.

## Changes to act on

### Into 1.9

- An Inconclusive background analysis now blocks promotion.
- A VirtualService with a single named route is now patched.
- `replicaProgressThreshold` added.
- v1.9.1 removed the install manifest's readinessProbe.
- v1.9.2 (also v1.8.5, v1.10.1): **dashboard binds `127.0.0.1`**. Anything behind
  a Service needs `--address 0.0.0.0`.

### 1.9 to 1.10

- **Default Traefik API group is `traefik.io`** (was `traefik.containo.us`). Older
  Traefik: set `--traefik-api-group` and `--traefik-api-version`.
- Job analysis with image pull errors is Inconclusive (was able to pass).
- Fixes worth having: blue-green analysis no longer succeeds early when the new
  ReplicaSet becomes unsaturated; scale-down delay on rollback; DestinationRule
  updated before weights on rollback; header and mirror routes removed on
  completion; lower controller memory.
- Datadog request timeout configurable (`requestTimeout`).
- Plugins can implement ping-pong and mirroring.

### 1.10 to 1.11

- **Web provider evaluates conditions on empty and non-JSON bodies** (they used to
  be Successful). Audit every `web` metric with a text response before upgrading.
- `maxTrafficWeight` below 1 is rejected.
- New: shared secret namespace for analysis args, Google and basic auth for the
  Prometheus provider, New Relic `accountId`, rollout duration metrics,
  notification `context` in templates.
- v1.11.0 patches ReplicaSet scale and ephemeral metadata instead of updating, and
  clears canary weights when switching a Rollout to blue-green.

## Procedure

1. Read-only: record versions and state.
   ```bash
   kubectl -n argo-rollouts get deploy argo-rollouts -o jsonpath='{..image}{"\n"}'
   kubectl get rollouts -A
   kubectl get rollouts -A -o json | jq -r '.items[]|select(.status.phase!="Healthy")|"\(.metadata.namespace)/\(.metadata.name) \(.status.phase)"'
   ```
2. Pick a window with no updates in progress; freeze deploys.
3. Diff CRDs, RBAC, ConfigMap and flags against the target tag. Check custom
   patches (args such as `--address`, plugin entries, IRSA annotations).
4. Apply CRDs first, server-side (mutating):
   `kubectl apply --server-side -k 'https://github.com/argoproj/argo-rollouts/manifests/crds?ref=v1.11.0'`
   Never delete and recreate a CRD: that deletes all Rollouts.
5. Apply the controller manifests or Helm upgrade (mutating).
6. Upgrade the kubectl plugin and dashboard to match.
7. Verify: controller ready, leader elected, no `forbidden` or CRD errors, one
   canary through end to end in a non-production cluster and one per region before
   the rest.

Rollback: reapply the previous controller manifests. Keep newer CRDs unless the
notes say otherwise, and remove fields the old controller does not know first.

## Helm

Community chart `argo/argo-rollouts` (`argoproj/argo-helm`); chart 2.44.2 ships
appVersion v1.11.0. Chart and app versions differ. Relevant values: `installCRDs`,
`keepCRDs`, `clusterInstall`, `controller.replicas`, `dashboard.enabled`. Keep
`keepCRDs: true`.

Upstream guidance (`docs/installation.md`): the controller holds no external
state; in-flight updates wait and resume when the new one starts.
