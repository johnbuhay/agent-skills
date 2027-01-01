# Istio considerations

Upstream: `docs/operator-manual/ingress.md` (Istio), `docs/user-guide/diffing.md`;
`argo-rollouts/docs/features/traffic-management/istio.md`.

## Injected sidecars

Injection changes Pods, not the Deployment in Git, so Deployments do not drift.
It does affect:

- **Hook and sync Jobs**: a classic sidecar keeps running, the Job never
  completes, the sync stays `Running`. Use Kubernetes native sidecars in your
  mesh, or opt the Job's pod template out with the label
  `sidecar.istio.io/inject: "false"` (then check mTLS policy still admits it).
- **Bare Pods** tracked directly: expect injected fields in diffs.
- **Injector upgrades** do not restart workloads; restart them deliberately.

## Traffic weights managed by another controller

With Argo Rollouts (or any controller that rewrites routes), syncing the Git
`VirtualService` resets weights until the controller corrects them.

```yaml
spec:
  ignoreDifferences:
    - group: networking.istio.io
      kind: VirtualService
      jqPathExpressions:
        - .spec.http[].route[].weight
    - group: networking.istio.io
      kind: DestinationRule
      jqPathExpressions:
        - '.spec.subsets[]?.labels."rollouts-pod-template-hash"'
  syncPolicy:
    syncOptions:
      - RespectIgnoreDifferences=true
      - ApplyOutOfSyncOnly=true
```

- `RespectIgnoreDifferences` does not apply on first creation.
- If a sync must change other fields of the same `VirtualService`, verify the
  result during a canary in a lower environment: list fields inside custom
  resources are easy to overwrite. Avoid syncing mid-rollout.
- Ignore weights only on routes a controller owns; otherwise a Git weight change
  never shows as `OutOfSync`. Target one object with `name` and `namespace`.

## Webhooks patched by istiod

`ValidatingWebhookConfiguration` and `MutatingWebhookConfiguration` objects from
Istio charts have `caBundle` (and on the validator, `failurePolicy`) updated at
runtime:

```yaml
spec:
  ignoreDifferences:
    - group: admissionregistration.k8s.io
      kind: ValidatingWebhookConfiguration
      jqPathExpressions:
        - .webhooks[]?.clientConfig.caBundle
        - .webhooks[]?.failurePolicy
    - group: admissionregistration.k8s.io
      kind: MutatingWebhookConfiguration
      jqPathExpressions:
        - .webhooks[]?.clientConfig.caBundle
  syncPolicy:
    syncOptions: [RespectIgnoreDifferences=true]
```

Confirm which fields drift in your Istio version with
`kubectl get validatingwebhookconfiguration <name> -o yaml --show-managed-fields`.

## Ordering an Istio upgrade

Sync waves within an app, or RollingSync steps across clusters: CRDs
(`ServerSideApply=true`), then control plane, then gateways, then workload
restarts. Never prune CRDs automatically (`Prune=false` or `Prune=confirm`):
removing them deletes every Istio resource.

## Health

Argo CD ships no health check for `networking.istio.io` kinds (it does for
`install.istio.io/IstioOperator` and Gateway API). A synced `VirtualService`
says nothing about whether routing works; verify with PostSync smoke tests or
metrics.

## Exposing argocd-server through Istio

The server multiplexes gRPC and HTTP on 8080 with its own TLS. Choose one:

- TLS `PASSTHROUGH` at the gateway to `argocd-server:443`; or
- terminate at the gateway with `server.insecure: "true"` in
  `argocd-cmd-params-cm` and protect the hop with mesh mTLS; CLI users may need
  `--grpc-web`; set `server.rootpath` / `server.basehref` for a subpath.

## Argo CD inside the mesh

Injecting Argo CD itself adds failure modes (startup ordering, Redis and
repo-server protocol detection, Git egress under `REGISTRY_ONLY`). Treat it as a
tested change. The controller's connections to remote cluster API endpoints need
egress; add `ServiceEntry` objects where egress is restricted. An Argo CD that
manages the mesh it depends on can deadlock a recovery, so keep a path that
bypasses the mesh (port-forward or `argocd --core`).
