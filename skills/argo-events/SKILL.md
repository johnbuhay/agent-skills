---
name: argo-events
description: "Operate, troubleshoot, author, secure, upgrade and contribute to Argo Events: EventSource, Sensor, Trigger and EventBus (JetStream, Kafka, deprecated NATS Streaming), every event source type, dependencies, filters, conditions, parameterization, retries, at-least-once delivery, dead-letter triggers, HA, RBAC, webhook authentication, Istio ingress for webhooks, AWS SQS/SNS with IRSA, Prometheus metrics and Argo Workflows triggers. Use when the user mentions argo-events, an argoproj.io EventSource, Sensor or EventBus manifest, events not firing, duplicate or lost events, a webhook returning errors, an eventbus-*-js pod, argo_events_* metrics, upgrading argo-events, or working in the argoproj/argo-events repository."
metadata:
  short_description: Connect event sources to triggers and troubleshoot missed events.
  category: Platform
---

# Argo Events

Checked 2026-12-29 against release **v1.9.14** (2026-12-14) and `master` at `57185e78`. `master` is well ahead of the v1.9 release branch; features marked **master-only** are not in v1.9.14.

## Mental model

```
producer -> EventSource pod -> EventBus (stream/topic) -> Sensor pod -> trigger target
            (CloudEvent)       JetStream | Kafka | STAN    deps, filters,   Workflow, k8s object,
                                                           conditions       HTTP, Lambda, ...
```

- One controller (`controller-manager`) reconciles all three CRDs (`eb`, `es`, `sn`) into a StatefulSet (EventBus) or a Deployment (EventSource, Sensor).
- EventSource and Sensor use the EventBus named `default` unless `spec.eventBusName` says otherwise. All three live in the same namespace.
- A Sensor dependency matches on `eventSourceName` (the EventSource object name) plus `eventName` (the map key under the source type).
- Event = CloudEvent: `context` (`id`, `source`, `subject` = eventName, `type` = source type, `time`, `datacontenttype`) plus `data` (webhook: `header`, `body`).

## Decision rules

| Question | Rule |
|---|---|
| Which EventBus | JetStream by default; Kafka when Kafka already exists or Sensors must scale active-active; never new STAN |
| Must a trigger not be silently lost | `atLeastOnce: true`. Without it `retryStrategy` and `dlqTrigger` have **no effect** |
| Duplicates acceptable | They must be: at-least-once redelivers. Make the target idempotent |
| `k8s` or `argoWorkflow` trigger | `k8s` create for a new object; `argoWorkflow` for `submit-from`, `resubmit`, `retry`, `resume`, `suspend`, `terminate`, `stop` |
| Trigger failure visibility | HTTP triggers treat any response as success unless `policy.status.allow` is set |
| Webhook exposure | Own Service and ingress; `spec.service` is meant for testing. Always set `authSecret` or provider signature secrets |

## Safe triage (read-only first)

```bash
kubectl -n $NS get eventbus,eventsource,sensor
kubectl -n $NS describe eventsource $NAME      # status.conditions: SourcesProvided, Deployed
kubectl -n $NS describe sensor $NAME           # DependenciesProvided, TriggersProvided, Deployed
kubectl -n $NS get pods -l eventsource-name=$ES -o wide
kubectl -n $NS logs -l sensor-name=$SN --tail=200
kubectl -n $NS logs -l eventbus-name=default -c main --tail=100
kubectl -n argo-events logs deploy/controller-manager --tail=200
```

Then follow one event through: EventSource log `Succeeded to publish an event` (with `eventID`) -> Sensor log `Triggering actions after receiving dependency` -> `Successfully processed trigger`. The first missing line is the broken hop. See [troubleshooting](references/troubleshooting.md).

Do not do these without the user's explicit go-ahead (all mutate, several lose events): delete or recreate an EventBus, its PVCs or its `*-js-server` / `*-js-client-auth` Secrets; rename a Sensor, trigger or dependency; scale Deployments by hand; delete or purge a JetStream stream, consumer or Kafka topic; change `LOG_LEVEL` to `debug` where payloads are sensitive.

## Best practices

- Pin `spec.jetstream.version` to an explicit NATS version; `latest` moves when the controller is upgraded.
- EventBus: 3 replicas, persistence, zone anti-affinity, a PodDisruptionBudget.
- Anchor string data filters (`^main$`): the value is a regular expression.
- Give each Sensor a dedicated ServiceAccount with only the verbs its triggers need.
- Never let unfiltered external payload fields set images, commands, namespaces or whole objects in a trigger.
- Lint manifests in CI with `argo-events lint`.
- Alert on `argo_events_events_sent_failed_total` and `argo_events_action_failed_total`.

## References

| File | Read when |
|---|---|
| [authoring](references/authoring.md) | Writing EventSource, Sensor, EventBus manifests; Workflows integration |
| [eventsources](references/eventsources.md) | Choosing or configuring a source type; HA behaviour per type |
| [sensors](references/sensors.md) | Dependencies, filters, conditions, parameters, trigger types |
| [delivery](references/delivery.md) | Loss, duplicates, retries, DLQ, ordering |
| [operations](references/operations.md) | Install, EventBus, HA, metrics, day-2 |
| [troubleshooting](references/troubleshooting.md) | Symptom to cause |
| [security](references/security.md) | RBAC, webhook auth, secrets, injection |
| [networking-aws](references/networking-aws.md) | Istio ingress for webhooks; SQS/SNS with IRSA |
| [upgrading](references/upgrading.md) | Version moves, STAN migration |
| [development](references/development.md) | Contributing to argoproj/argo-events |
