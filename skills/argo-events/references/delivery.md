# Delivery semantics, retries, dead letters

Read from `pkg/sensors/listener.go`, `pkg/eventbus/` and the source implementations (same listener and bus consumer code in v1.9.14).

## Hop 1: producer to EventBus

- Webhook-style sources answer 200 only after the publish succeeds, 500 `failed to record event` otherwise, so senders that retry will retry.
- SQS: the message is deleted only after a successful publish (or when a source `filter` drops it). Publish failure leaves it for redelivery after the visibility timeout.
- Each delivery gets a **new** event `id`, so a redelivered source message is a new event; bus de-duplication does not catch it.
- Other sources differ in acknowledgement behaviour. Read `pkg/eventsources/sources/<type>/start.go` before promising anything.
- Calendar without persistence and pub/sub style sources cannot replay what was missed while down.

## Hop 2: EventBus to trigger

| Setting | Behaviour |
|---|---|
| `atLeastOnce: false` (default) | trigger runs in the background, message acknowledged at once. A failure is logged and counted; **no retry**; a crash loses it |
| `atLeastOnce: true` | trigger runs before the acknowledgement. A crash mid-action causes redelivery |

Consequences that surprise people:

- `retryStrategy` only works with `atLeastOnce: true`. Otherwise the call returns success immediately.
- With `atLeastOnce: true`, after retries are exhausted the message is **still acknowledged**. It is gone unless `dlqTrigger` handles it.
- No `retryStrategy` means one attempt.
- Default `policy` and HTTP handling: a 500 response is success unless `policy.status.allow` excludes it.
- Slow synchronous triggers throttle that trigger's consumption (messages are processed one at a time per trigger).

`retryStrategy`: `steps`, `duration` (`"2s"`; a bare integer is nanoseconds), `factor`, `jitter`.

## Dead letter trigger (since v1.9.3)

`dlqTrigger` is a second trigger, run when the main one fails after all retries. Validation requires `atLeastOnce: true` on **both**.

```yaml
  triggers:
    - atLeastOnce: true
      retryStrategy: {steps: 3, duration: 2s, factor: 2}
      template:
        name: notify
        http: {url: "http://receiver.ci.svc/events", method: POST, payload: [{src: {dependencyName: dep, dataKey: body}, dest: body}]}
      policy:
        status: {allow: [200, 201, 202]}
      dlqTrigger:
        atLeastOnce: true
        retryStrategy: {steps: 5, duration: 5s, factor: 2}
        template:
          name: notify-dlq
          kafka:
            url: kafka.kafka.svc:9092
            topic: events-dlq
            partition: 0
            payload:
              - src: {dependencyName: dep}
                dest: event
```

If the DLQ trigger also fails, the event is dropped with an error log and `argo_events_action_retries_failed_total` for the DLQ trigger name. This is not a queue DLQ: nothing is replayable unless your `dlqTrigger` stores the event.

`sqs.dlq: true` is unrelated: it only leaves messages that cannot be marshalled (for example invalid JSON with `jsonBody`) unacknowledged so the SQS redrive policy moves them.

## Bus retention and consumers

- JetStream stream `default`, subjects `default.<eventsource>.<event>`. Defaults: `maxMsgs: 50000`, `maxAge: 168h`, `discard` old, `duplicates: 300s`, `replicas: 3`. A Sensor down long enough on a busy bus loses the oldest events.
- `streamConfig` applies when the stream is **created**; editing it later does not alter an existing stream.
- Durable consumer name is a hash of Sensor, trigger and dependency names, and starts at new messages only. Renaming any of them abandons the backlog.
- A new Sensor does not see earlier events.
- Kafka: offsets are committed transactionally; `atLeastOnce: false` runs the action after the commit, `true` before it.
- `atLeastOnce` never means exactly once. Make targets idempotent.
