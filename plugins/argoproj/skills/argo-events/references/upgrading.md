# Upgrading

No upgrade guide exists in the repo. Sources: GitHub release notes, `CHANGELOG.md`, `docs/releases.md`.

```bash
gh api repos/argoproj/argo-events/releases --jq '.[:10][].tag_name'
kubectl -n argo-events get deploy controller-manager -o jsonpath='{.spec.template.spec.containers[0].image}'
kubectl get eventbus -A -o custom-columns=NS:.metadata.namespace,NAME:.metadata.name,JS:.spec.jetstream.version,STAN:.spec.nats
```

- The two most recent minor lines are supported. All argo-events images (controller, `ARGO_EVENTS_IMAGE`, webhook) must be the same version.
- `v1.15.0` and `v1.15.1` are retracted in `go.mod` (published by mistake); do not pick them.

## Changes worth checking within v1.9

| Since | Change |
|---|---|
| 1.9.3 | `dlqTrigger`, `argo_events_action_retries_failed_total` |
| 1.9.10 | NATS 2.10.29 |
| 1.9.11 | readiness probes on EventBus StatefulSet; GCP Pub/Sub client v2; lease timing env vars; Kafka MSK IAM |
| 1.9.12 | NATS 2.14.4 becomes `latest`; JetStream store encryption uses the real generated key on 2.10+; optional JetStream TLS; TLS CA with no valid PEM rejected; webhook size limit applied to form posts; no leader election with one replica |
| 1.9.13 | streams and KV store recreated when a Sensor connects |
| 1.9.14 | dependency security fixes, expression library moved to `expr-lang/expr`, bundled argo CLI v4.1.7 |

## Procedure (mutating)

1. Back up: `kubectl get eventbus,eventsource,sensor -A -o yaml`, and the `eventbus-*-js-server` Secrets (handle as secrets).
2. Read every release note in the range. Lint manifests with the **target** image.
3. Upgrade non-production first. Apply the target `install.yaml` (includes CRDs); apply CRDs before the controller if you manage them separately.
4. The controller re-renders EventSource and Sensor Deployments with the new image: expect restarts, a gap for Recreate-type sources, and possibly missed events from non-replayable sources.
5. Move NATS separately: set `spec.jetstream.version` explicitly, one EventBus at a time, with quorum healthy. An EventBus on `version: latest` moves with the controller.
6. Verify conditions, send a test event, watch failure metrics.

Rollback: re-apply the previous manifests. After NATS has re-encrypted the store (1.9.12 on 2.10+) or been upgraded, an older controller or server may not read it; plan to recreate the bus (loses buffered events). This rollback risk is inferred, not tested.

## STAN (`spec.nats`) to JetStream

STAN is end-of-life and deprecated. There is no in-place conversion:

1. Create a second EventBus with a different name (`jetstream`).
2. Point EventSources and Sensors at it with `eventBusName`. Buffered STAN events and partial `&&` state are not carried over; drain or pause producers first.
3. Verify, then delete the old EventBus (destructive).

## Coming after v1.9.14 (master-only today)

Webhook `basicAuth`, `replicas: 0`, EventSource `revisionHistoryLimit`, NATS `maxReconnects`, Redis connection URL, SNS `stsEndpoint`, JetStream `clientAdvertise`. Re-check the release notes before using any of them.
