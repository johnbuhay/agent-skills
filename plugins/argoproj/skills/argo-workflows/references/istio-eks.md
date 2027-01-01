# Istio and EKS

Upstream: `docs/sidecar-injection.md`. Statements marked *(Istio)* or *(AWS)* are platform behaviour, not checked against Argo source.

Upstream's own advice: injected sidecars are awkward for run-to-completion pods, and the simplest fix is no injection.

## Choose one

1. **No injection** for workflow namespaces or pods, when the workflow does not need mesh identity *(Istio)*:

   ```yaml
   spec:
     podMetadata:
       labels:
         sidecar.istio.io/inject: "false"
   ```

   Set it in controller `workflowDefaults` for a namespace-wide policy. Check that `STRICT` mTLS destinations are not then unreachable.
   This removes mesh authorization for those pods: get it agreed, and cover with NetworkPolicy.

2. **Native sidecars** (Kubernetes init container with `restartPolicy: Always`; enable in Istio or per pod with
   `sidecar.istio.io/nativeSidecar: "true"`) *(Istio)*. The proxy starts before Argo's `init`, and the kubelet stops it after the
   regular containers exit, so Argo does not need to kill it. Prefer this on recent Kubernetes and Istio.

3. **Classic sidecar**, with the settings below.

## Classic sidecar behaviour

When the main containers finish, the controller execs into each still-running container and signals PID 1.
For containers that are not Argo's, the default command is `/bin/sh -c 'kill -<signal> 1'`, then SIGKILL after
`terminationGracePeriodSeconds` (30s default). Requirements:

- controller RBAC includes `pods/exec` with `create` (bundled roles do);
- the proxy image has `/bin/sh`. Distroless proxy images do not, so override:

```yaml
spec:
  podMetadata:
    annotations:
      workflows.argoproj.io/kill-cmd-istio-proxy: '["pilot-agent", "request", "POST", "quitquitquit"]'
      proxy.istio.io/config: |
        holdApplicationUntilProxyStarts: true   # (Istio) main waits for the proxy
```

Put both in `workflowDefaults` so every workflow gets them.

## Symptoms

| Symptom | Cause | Fix |
|---|---|---|
| Node stays Running, pod shows `istio-proxy` only | proxy not killed: no shell, no `pods/exec`, webhook denying exec | kill-cmd annotation, RBAC, or native sidecar |
| `init` fails to fetch artifacts or git, connection refused | classic sidecar is not yet running while traffic is redirected *(Istio)* | native sidecar, or exclude destinations from capture |
| First network call of main fails | proxy not ready | `holdApplicationUntilProxyStarts` |
| Controller logs exec errors | exec blocked by policy or distroless proxy | as above |
| TLS to the Kubernetes API fails | API traffic captured | exclude the API server address |
| argo-server UI 503 behind a gateway | server speaks HTTPS by default | DestinationRule with TLS origination, or run `--secure=false` inside enforced mTLS |

Excluding destinations *(Istio)*: `traffic.sidecar.istio.io/excludeOutboundPorts` or `excludeOutboundIPRanges`.
Excluding port 443 removes mesh control of all HTTPS egress; prefer a narrow IP range.

Also: `daemon: true` templates and `resource` templates still get a sidecar; `http` and `plugin` agent pods do too.
Sidecar resources are added to every step, which matters for wide fan-outs. A `Sidecar` resource limiting egress
config reduces proxy memory *(Istio)*.

## EKS identity *(AWS)*

- IRSA needs the role trust policy for the cluster's OIDC provider, namespace and ServiceAccount. Each cluster has its own issuer.
- Pod Identity needs the agent add-on and one association per cluster, namespace and ServiceAccount; role trusts `pods.eks.amazonaws.com`.
  Its local credential endpoint `169.254.170.23` must be reachable from the `init` and `wait` containers; if a mesh or
  NetworkPolicy blocks it in `init`, exclude that address from capture.
- Both are read through the AWS SDK default chain with `useSDKCreds: true`. See [artifacts.md](artifacts.md).
- Block pod access to node instance credentials (IMDS hop limit 1) so a missing role fails closed.

## Multi-region fleet

- One controller per cluster. Argo has no multi-cluster scheduler in the releases checked.
- Same `WorkflowTemplate`s everywhere through GitOps; region differences as parameters or per-namespace `artifact-repositories`.
- Bucket per region (or replicated) to avoid cross-region transfer.
- A shared archive database needs a distinct `persistence.clusterName` per cluster.
- Cross-cluster locks: `database: true` mutexes with a shared database and unique `controllerName`; clock sync and database availability then gate workflows.
- CronWorkflows deployed to several clusters all fire. Use a lock, or enable them in one region.
- Spot and consolidation: retries with `OnError`, idempotent steps, PodDisruptionBudgets.
