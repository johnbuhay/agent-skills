# Troubleshooting

Start with the read-only commands in `SKILL.md`. Record context, namespace, region
and controller version. Fixes below that change the cluster need approval.

## Rollout does not progress

| Symptom | Likely cause | Check, then fix |
| --- | --- | --- |
| `Paused`, `CanaryPauseStep` or `BlueGreenPause` | intended pause | `status.pauseConditions`; promote when verified |
| `Paused`, `InconclusiveAnalysisRun` | neither condition matched, no conditions, job image pull failure | read measurements; fix template; promote or abort |
| `spec.paused: true` | manual pause, or left in Git | remove from the manifest |
| `Progressing`, canary pods Pending | capacity, quota, required anti-affinity, IPs | `describe pod`, events |
| Canary ready, weight unchanged | pods not yet at step count; unavailable stable; router error | events `TrafficRoutingError`, controller log `waiting for` |
| `ProgressDeadlineExceeded` | pods not becoming ready in time | pod logs and probes; set `progressDeadlineAbort` if it should abort |
| `InvalidSpec` | validation or missing reference (Service, template, VirtualService route) | `status.message`; `lint` with all referenced files |
| Nothing happens at all | controller down, wrong `--instance-id`, `--namespaced` elsewhere | controller pods, logs, leader lease |
| Stuck after a Git change | ConfigMap or Secret changed without a template change | hashed names |

## Degraded or aborted

1. `status.message` names the trigger: analysis failure, progress deadline, or a
   person.
2. Failed analysis: inspect `status.metricResults[]`: `phase`, `value`,
   `message`. Run the resolved query by hand.
3. `Error` phase means the provider could not be queried: DNS, mesh mTLS from the
   controller, auth, timeout, bad JSONPath. A controller without a sidecar cannot
   reach a STRICT mTLS Prometheus.
4. Fix, then push a new template or `retry` (restarts from step 0).

## Analysis

| Symptom | Cause |
| --- | --- |
| `reflect: slice index out of range` or `[]` failing | empty query result; guard with `len(result) == 0` as you intend |
| `NaN` values failing | zero traffic (0/0) |
| `mismatched types <nil> and float64` (Datadog) | empty result; use `default(result, 0)` |
| Run never finishes | `interval` without `count` |
| Passes although the canary is broken | query includes stable traffic, too short a window, `dryRun`, or `or vector` style defaults hiding missing data |
| `already exists` or missing template | wrong namespace, or missing `clusterScope: true` |

## Istio

| Symptom | Cause and fix |
| --- | --- |
| Weights revert during an update | GitOps reapplying the VirtualService; ignore the fields |
| Error about routes | route name not found, or several routes and `routes` omitted |
| Error `Stable Service ... not found in route` or subset not found | destinations in the route do not match the Rollout |
| Canary gets no mesh traffic | caller has no sidecar, `mesh` gateway or host missing, another VirtualService for the same host wins |
| Gets traffic but metrics empty | wrong labels: host-level by `destination_service_name`, subset-level by pod |
| 503s right after a switch | config propagation; raise `scaleDownDelaySeconds`; check connection draining and `outlierDetection` |
| `delaying destination rule switch` in logs | a ReplicaSet is not fully available yet (subset-level) |
| Uneven split with long-lived gRPC or HTTP/2 | weights apply per request at the client proxy, not for passthrough TCP; check the port is declared as HTTP/gRPC |

Live view:

```bash
kubectl -n NS get vs NAME -o jsonpath='{.spec.http[*].route[*].weight}{"\n"}'
kubectl -n NS get dr NAME -o jsonpath='{range .spec.subsets[*]}{.name}{" "}{.labels}{"\n"}{end}'
kubectl -n NS get svc web-stable web-canary -o jsonpath='{range .items[*]}{.metadata.name}{" "}{.spec.selector}{"\n"}{end}'
kubectl -n NS get rollout NAME -o jsonpath='{.status.canary.weights}{"\n"}'
```

## ALB

- 502s or no healthy targets at switch: missing readiness gates, selector swap;
  use ping-pong and `--aws-verify-target-group`.
- Verification failing: `AWS_REGION` unset or missing Describe permissions.
- Annotation present but ALB unchanged: check the AWS Load Balancer Controller
  logs and API throttling.
- Ingress ignored: class not in `--alb-ingress-classes`.

## Scaling and replicas

- Total pods near double: normal for traffic-routed canary and blue-green.
- Old pods linger: `scaleDownDelaySeconds`, `abortScaleDownDelaySeconds: 0`, or
  `scaleDownDelayRevisionLimit` unset across rapid releases.
- Deployment and Rollout both full size after migration: `scaleDown` is `never`,
  or GitOps restores the Deployment replicas with `onsuccess` (which scales down
  only after the first revision).
- Replicas flapping: Git sets `spec.replicas` while an HPA also does.

## Controller

- Restart loops after config change: plugin download or checksum failure; read the
  first log lines.
- `forbidden` errors: RBAC not updated with the upgrade, or namespaced install
  without CRDs.
- Unknown field rejected or silently dropped: CRDs older than the controller or
  manifest.
- High memory: lower `revisionHistoryLimit`; upgrade (v1.10 reduced informer
  memory).

## Dashboard unreachable after upgrade

It binds to `127.0.0.1` since v1.9.2 / v1.10.1; behind a Service it needs
`--address 0.0.0.0` (read [security.md](security.md) first).
