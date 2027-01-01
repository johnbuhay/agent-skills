# Authoring Rollouts

Upstream: `docs/features/specification.md`, `canary/`, `bluegreen.md`, `docs/migrating.md`,
`hpa-support.md`, `anti-affinity/`, `ephemeral-metadata.md`. Validate offline with
`kubectl argo rollouts lint -f file.yaml`; put the Services, Ingresses and
VirtualServices in the same file so references are checked too.

## Contents

Canary; blue-green; defaults; validation rules; workloadRef migration; HPA;
anti-affinity and metadata.

## Canary with traffic routing and analysis

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Rollout
metadata:
  name: web
spec:
  replicas: 6                      # omit from Git if an HPA owns it
  revisionHistoryLimit: 3
  progressDeadlineSeconds: 600
  progressDeadlineAbort: true
  selector:
    matchLabels: {app: web}
  template:
    metadata:
      labels: {app: web}
    spec:
      containers:
        - name: web
          image: argoproj/rollouts-demo:blue
          ports: [{name: http, containerPort: 8080}]
          readinessProbe: {httpGet: {path: /, port: http}}
          resources: {requests: {cpu: 50m, memory: 64Mi}}
  strategy:
    canary:
      canaryService: web-canary
      stableService: web-stable
      trafficRouting:
        istio:
          virtualService: {name: web, routes: [primary]}
      analysis:                    # background: runs alongside the steps
        startingStep: 1            # zero-based step index
        templates: [{templateName: success-rate}]
        args: [{name: service, value: web-canary}]
      steps:
        - setWeight: 5
        - pause: {duration: 5m}
        - setWeight: 25
        - pause: {duration: 10m}
        - setWeight: 50
        - pause: {}                # waits for promote
```

Step types (exactly one per list item): `setWeight`, `pause`, `setCanaryScale`,
`setHeaderRoute`, `setMirrorRoute`, `analysis`, `experiment`, `plugin`.

- `pause.duration` accepts `s`, `m`, `h`; a bare number is seconds; `{}` waits forever.
- A `setCanaryScale` stays in effect for later steps until
  `setCanaryScale: {matchTrafficWeight: true}`. Scaling to 10% and then
  `setWeight: 90` sends 90% of traffic to 10% of the pods.
- `setCanaryScale` takes `replicas`, `weight` (percent of `spec.replicas`) or
  `matchTrafficWeight`.
- `dynamicStableScale: true` shrinks stable as weight moves. An abort then drains
  back gradually as stable pods return.
- `minPodsPerReplicaSet` sets a floor per ReplicaSet (capped at `replicas`).
- `replicaProgressThreshold: {type: Percent|Pod, value: N}` lets a step proceed
  without every pod available (since v1.9). It is a field of `strategy.canary`;
  upstream `specification.md` shows it among the steps, which the types do not.
- `maxSurge` and `maxUnavailable` (default 25% each) drive replica math only
  without `trafficRouting`. With no `steps` the canary behaves like a rolling update.

## Blue-green

```yaml
spec:
  replicas: 4
  strategy:
    blueGreen:
      activeService: web-active
      previewService: web-preview
      autoPromotionEnabled: false   # default true
      previewReplicaCount: 1        # scaled to full before the switch
      scaleDownDelaySeconds: 600    # fast rollback window after the switch
      prePromotionAnalysis:
        templates: [{templateName: smoke}]
        args: [{name: url, value: "http://web-preview"}]
      postPromotionAnalysis:
        templates: [{templateName: success-rate}]
        args: [{name: service, value: web-active}]
```

Order: scale new, point preview at it, pre-promotion analysis, pause (if
configured), scale to full, switch active, post-promotion analysis, mark stable,
scale old down after the delay. `autoPromotionSeconds` promotes after that long
paused (ignored when `autoPromotionEnabled: false`, per `docs/features/bluegreen.md`).
On ALB, blue-green selector swaps cannot be made downtime-free; prefer canary with
ping-pong.

## Defaults worth knowing

| Field | Default |
| --- | --- |
| `replicas` | 1 |
| `revisionHistoryLimit` | 10 |
| `progressDeadlineSeconds` | 600 (abort only if `progressDeadlineAbort: true`) |
| `scaleDownDelaySeconds` | 30 (blue-green, or traffic-routed canary) |
| `abortScaleDownDelaySeconds` | 30; `0` keeps the new ReplicaSet up (not used by replica-based canary) |
| `analysis.successfulRunHistoryLimit`, `unsuccessfulRunHistoryLimit` | 5 |

## Validation rules (from `pkg/apis/rollouts/validation/`)

- Exactly one of `blueGreen` or `canary`; one of `template` or `workloadRef`.
- `canaryService` and `stableService` must differ, as must active and preview.
- Traffic routing needs both canary and stable Services, except Istio with a
  `destinationRule`, ping-pong, or plugins.
- `setWeight` within 0..100, or `maxTrafficWeight` (nginx and plugins only).
- `setCanaryScale`, header and mirror steps, experiment `weight`,
  `dynamicStableScale` and canary `scaleDownDelaySeconds` need `trafficRouting`.
- `dynamicStableScale` excludes `scaleDownDelaySeconds`.
- Header and mirror route names must appear in `trafficRouting.managedRoutes`.
- ALB header matches support `exact` only.
- `maxSurge` and `maxUnavailable` cannot both be zero.
- `progressDeadlineSeconds` must exceed `minReadySeconds`.
- `scaleDownDelayRevisionLimit` cannot exceed `revisionHistoryLimit`.
- Step or blue-green analysis must terminate: a metric with `interval` but no
  `count` runs forever and is rejected there (allowed for background analysis).

## Migrating from a Deployment

Two ways. Convert (change `apiVersion`, `kind`, `strategy`), or reference:

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Rollout
metadata:
  name: web
spec:
  replicas: 5
  selector:
    matchLabels: {app: web}
  workloadRef:
    apiVersion: apps/v1
    kind: Deployment
    name: web
    scaleDown: progressively     # never | onsuccess | progressively
  strategy:
    canary:
      steps:
        - setWeight: 20
        - pause: {}
```

Zero-downtime checklist:

1. Install controller and CRDs; confirm the version.
2. Apply the Rollout next to the running Deployment. It creates its own pods, so
   capacity briefly doubles; check quota, node headroom and IP space (EKS VPC CNI).
3. Make sure existing Services select both sets of pods during the overlap.
4. Watch `status.workloadObservedGeneration` against the annotation
   `rollout.argoproj.io/workload-generation`.
5. With a traffic router, point routes at the new Services only once the Rollout
   is healthy.
6. Retarget HPA, KEDA, PDB-dependent dashboards and alerts to the Rollout.
7. Scale the Deployment down (`scaleDown`, or `replicas: 0` yourself).

After migration, pod template changes go into the Deployment. In GitOps, stop Git
from restoring the Deployment's replica count (remove `replicas` or ignore it).
`progressively` scales the Deployment back up if revision 1 fails.

Never delete a Deployment serving traffic before the Rollout is Healthy. To go
back, scale the Deployment up and verify before removing the Rollout.

## HPA

`scaleTargetRef: {apiVersion: argoproj.io/v1alpha1, kind: Rollout, name: web}`.
The HPA writes `spec.replicas`; the controller distributes them.

- Replica canary: the total is split by weight.
- Traffic-routed canary: stable stays at `spec.replicas`, canary is added on top.
- Blue-green: both sides scale together, unless `previewReplicaCount` pins preview.
- One HPA averages stable and canary pods, so a leaking canary scales stable too.
  A pinned `setCanaryScale` limits that.
- Omit `replicas` from the Git manifest so syncs do not fight the HPA.
- VPA can also target a Rollout (`docs/features/vpa-support.md`).

## Anti-affinity and pod metadata

```yaml
strategy:
  canary:
    antiAffinity:
      preferredDuringSchedulingIgnoredDuringExecution: {weight: 100}
```

Keeps new pods off nodes running the previous version, which reduces churn from
node scale-down after an update. Exactly one of the `required...` or
`preferred...` forms; `required` can leave pods Pending and add nodes.

`canaryMetadata` / `stableMetadata` (canary) and `previewMetadata` /
`activeMetadata` (blue-green) label pods by role. Labels are patched in place on
promotion, so processes and sidecars that read them only at start keep the old
value. Do not repeat keys already in `spec.template.metadata`.

Config changes do not start a rollout. Use hashed ConfigMap and Secret names
(Kustomize generators; see `docs/features/kustomize.md` for the transformer
config) and delay pruning the old ones until the rollout finishes.
