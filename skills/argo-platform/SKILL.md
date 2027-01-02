---
name: argo-platform
description: How the Argo projects fit together and which to use. Use for designing a GitOps or delivery platform, combining Argo CD with Rollouts, Workflows and Events, choosing between them or alternatives inside the family, fleet and multi-cluster topology, promotion across environments, or a problem that spans more than one Argo project.
metadata:
  short_description: Design GitOps platforms with Argo CD, Rollouts, Workflows and Events.
  category: Platform
---

# Argo as a platform

When available, load the project skill for detail: `argo-cd`<!-- skill -->, `argo-workflows`<!-- skill -->, `argo-events`<!-- skill -->, `argo-rollouts`<!-- skill -->, `argo-helm`<!-- skill -->, `argo-ui`<!-- skill -->.

## Who owns what

| Question | Project | It does not |
|---|---|---|
| What should be running, from Git? | Argo CD | build, test, or shift traffic |
| How does a new version take traffic safely? | Argo Rollouts | decide which version to deploy |
| How do I run a multi-step job? | Argo Workflows | watch Git for desired state |
| What should happen when something occurs? | Argo Events | run long work itself; it triggers others |
| How is all of this installed? | argo-helm (community-maintained charts) | replace upstream upgrade notes |
| Shared React components and UI extensions | argo-ui | ship a product on its own |

## The usual pipeline

1. A source event reaches an EventSource; a Sensor filters it and submits a Workflow. Plain CI works too; use Events only when you need its sources or routing.
2. The Workflow builds, tests and publishes an image, then changes the version **in Git** (a pull request for production).
3. Argo CD syncs the change.
4. A Rollout shifts traffic, and AnalysisRuns gate each step on metrics.

Keep Git the only path to production: a Workflow or Sensor that patches live objects fights Argo CD's self-heal and leaves no review.

## Seams that cause incidents

| Seam | Rule |
|---|---|
| Argo CD and Rollouts traffic routing | The controller edits Istio VirtualService weights and Service selectors. Ignore those fields in the Application and add `RespectIgnoreDifferences=true`, or sync reverts a canary mid-flight. |
| Argo CD and Rollouts rollback | Aborting returns traffic to stable but Git still names the new version. Revert in Git. |
| Argo CD and HPA | Do not declare `replicas` on an autoscaled workload. |
| Sensor creating Workflows | Grant `create` on workflows in the target namespace only; event payloads are untrusted input, so pass them as parameters and never into scripts, images or commands. |
| Argo CD managing Workflows | Submitted Workflows are not in Git; let TTL clean them up and do not have Argo CD track them. |
| Workflow pods in an Istio mesh | A sidecar that never exits or starts late breaks steps; see the Workflows skill. |
| CRD upgrades | Several charts and manifests own cluster-wide CRDs. Two installations at different versions in one cluster conflict. Deleting a CRD deletes every object of that kind. |

## Fleet topology

| Model | Fits | Cost |
|---|---|---|
| Argo CD per cluster | isolation, per-region blast radius | many instances to upgrade and observe |
| Hub Argo CD managing many clusters | one view, central policy | the hub holds credentials for every cluster and is a shared failure point |
| Hub per region or environment | middle ground | more ApplicationSet and RBAC design |

Rollouts, Events and Workflows controllers run in each cluster that needs them. Upgrade in rings: non-production, one region, the rest, with a soak between.

## Before recommending a design

State the failure mode of each controller being down (running workloads keep running; sync, promotion, triggering or workflow progress stops), how it is monitored, how it is restored, and who can do what through RBAC.
