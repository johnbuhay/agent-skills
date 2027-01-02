---
name: argo-rollouts
description: "Operate, troubleshoot, author, secure, upgrade and develop Argo Rollouts. Covers the Rollout spec, canary and blue-green, Deployment migration with workloadRef, Istio (host and subset level), ALB and plugin traffic routing, header and mirror routes, AnalysisTemplate, AnalysisRun, Experiment and metric providers, abort, promote, retry, undo and rollback windows, HPA, notifications, Argo CD integration, controller metrics, and contributing. Use when a task mentions Argo Rollouts, a Rollout, AnalysisTemplate or AnalysisRun manifest, kubectl argo rollouts, progressive delivery on Kubernetes, a canary or blue-green that is stuck, paused, Degraded or aborted, traffic weights not shifting in a VirtualService or ALB, or migrating a Deployment to a Rollout."
metadata:
  short_description: Plan and troubleshoot canary and blue-green deployments on Kubernetes.
  category: Platform
---

# Argo Rollouts

Checked on 2026-12-29 against release v1.11.0 (also v1.10.2 and v1.9.3) and the
default branch of `argoproj/argo-rollouts` (commit 0c1c2cd9). The default branch is
ahead of v1.11.0: for example the `RolloutPlugin` CRD (StatefulSet plugins) is not
in any of these releases. Confirm the running version first.

## Mental model

- A `Rollout` replaces a Deployment. The controller owns ReplicaSets labelled
  `rollouts-pod-template-hash`, one **stable** and one **new** (canary or preview).
- **Canary** walks `steps`. **Blue-green** switches the `activeService` selector.
- Without `trafficRouting`, canary weight is approximated by replica counts.
  With it, a mesh or ingress object carries the weight and the stable ReplicaSet
  stays at full size unless `dynamicStableScale` is set.
- **Abort** returns traffic to stable and marks the Rollout `Degraded`. The spec
  still names the new version; nothing is written back to Git.
- An `AnalysisRun` result drives the update: Successful continues, Failed or Error
  aborts, Inconclusive pauses for supervisor.
- The first revision skips steps and analysis.

## Decision rules

| Situation | Choose |
| --- | --- |
| Mesh or weighted ingress available, need small percentages | canary with `trafficRouting` |
| Istio, clients call one in-mesh hostname | subset-level (DestinationRule) |
| Istio, gateway traffic or per-version Service metrics | host-level (two Services) |
| Cannot run two versions on the same traffic | blue-green (still check DB and queue consumers) |
| Queue workers, no Service traffic | canary by replicas with job or custom-metric analysis, or keep a Deployment |
| Resource headroom is tight | `dynamicStableScale: true`, or `setCanaryScale`; both need `trafficRouting` |
| Keep the Deployment manifest | `workloadRef` |

## Safe triage (read-only first)

```bash
kubectl config current-context        # confirm cluster and region before anything
kubectl -n NS get rollout,analysisrun,experiment,rs,svc
kubectl argo rollouts -n NS get rollout NAME          # tree: revisions, pods, analysis
kubectl -n NS get rollout NAME -o jsonpath='{.status.phase}{"  "}{.status.message}{"\n"}'
kubectl -n NS get rollout NAME -o jsonpath='{.status.pauseConditions}{"  "}{.status.abort}{"  "}{.status.currentStepIndex}{"\n"}'
kubectl -n NS get analysisrun ARNAME -o yaml          # status.metricResults[].measurements
kubectl -n NS describe rollout NAME                   # events
kubectl -n argo-rollouts logs deploy/argo-rollouts --since=30m | grep 'NAME'
kubectl -n NS get virtualservice,destinationrule -o yaml   # Istio: live weights and hashes
```

Then read [troubleshooting.md](references/troubleshooting.md).

## Commands that change production (ask before running)

| Command | Effect |
| --- | --- |
| `kubectl argo rollouts promote NAME --full` | skips all remaining steps, pauses and analysis |
| `kubectl argo rollouts promote NAME` | advances one step; during an analysis or experiment step it skips that check |
| `kubectl argo rollouts abort NAME` | shifts traffic back to stable |
| `kubectl argo rollouts undo NAME` | rewrites the pod template to an older revision |
| `kubectl argo rollouts retry rollout NAME` | restarts an aborted update from step 0 |
| `kubectl argo rollouts restart NAME` | evicts pods |
| `kubectl argo rollouts terminate analysisrun AR` | ends the run; it is assessed Successful unless a limit is already exceeded |
| `kubectl delete rollout NAME` | removes the workload and its pods |
| `kubectl delete crd rollouts.argoproj.io` | deletes every Rollout in the cluster |

## Best practices

- Pin the controller, CLI and CRDs to one release. Upgrade CRDs with the controller.
- Put at least one automated analysis in every production canary; dry-run new
  metrics (`dryRun`) before letting them gate.
- Make analysis conditions explicit about empty results and `NaN`
  (`len(result) == 0`, `isNaN`), and query only canary series.
- Always set `interval` together with `count` (or `consecutiveSuccessLimit`
  knowingly) on step analysis.
- In GitOps, ignore the fields the controller owns (see
  [operations.md](references/operations.md)).
- Keep `revisionHistoryLimit` small on large fleets.
- Keep updates short (minutes to an hour or two). Rollouts tracks one stable and
  one new version, not a train of them.
- One controller per cluster; there is no central multi-cluster controller. In a
  multi-region fleet, roll out region by region with your delivery tooling.

## References

| File | Read for |
| --- | --- |
| [authoring.md](references/authoring.md) | Rollout spec, canary, blue-green, workloadRef migration, HPA, anti-affinity |
| [traffic-routing.md](references/traffic-routing.md) | Istio in depth, ALB, other routers, plugins, header and mirror routes |
| [analysis.md](references/analysis.md) | AnalysisTemplate, AnalysisRun, Experiment, providers, Istio PromQL |
| [operations.md](references/operations.md) | promote, abort, rollback, Argo CD, notifications, controller metrics and flags |
| [troubleshooting.md](references/troubleshooting.md) | symptom to cause to fix |
| [security.md](references/security.md) | RBAC, secrets, dashboard, plugins, analysis as a code-execution path |
| [upgrading.md](references/upgrading.md) | 1.9 to 1.11 changes and upgrade procedure |
| [development.md](references/development.md) | repo layout, build, test, codegen, contributing |

Upstream docs live under `docs/` in the repository (published at
`argo-rollouts.readthedocs.io`); examples in `examples/` and `argoproj/rollouts-demo`.
