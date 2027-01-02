# EventSource types

`spec.<key>` is a map of eventName to config. Event names must be unique across the whole object, even across types. Setup guides: `docs/eventsources/setup/`; examples: `examples/event-sources/`.

"LB" (load-balanced): replicas all serve, Deployment uses RollingUpdate. "A/P": replicas elect one leader, Deployment uses Recreate (brief gap on rollout). One object cannot mix LB and A/P types.

| Spec key | Source | HA | Notes |
|---|---|---|---|
| `amqp` | AMQP / RabbitMQ | A/P | `url` or `urlSecret`, `consume.autoAck` |
| `azureEventsHub` | Azure Event Hubs | A/P | |
| `azureQueueStorage` | Azure Queue Storage | LB | `dlq`, `decodeMessage` |
| `azureServiceBus` | Azure Service Bus | A/P | queue, or topic plus subscription |
| `bitbucket` | Bitbucket Cloud | LB | webhook |
| `bitbucketserver` | Bitbucket Server | LB | `webhookSecret` |
| `calendar` | cron `schedule` or `interval` | A/P | `timezone`, `exclusionDates`, `persistence` catch-up |
| `emitter` | Emitter | A/P | |
| `file` | filesystem watch | A/P | needs a mounted volume; `polling` |
| `generic` | your gRPC server | A/P | `url`, `config` |
| `gerrit` | Gerrit | LB | webhook |
| `github` | GitHub | LB | `apiToken` or `githubApp`, `webhookSecret` |
| `gitlab` | GitLab | LB | `accessToken`, `secretToken` |
| `hdfs` | HDFS | A/P | |
| `kafka` | Kafka | A/P | `consumerGroup`, `sasl`, `tls`, `awsMskIamAuth`, `schemaRegistry` |
| `minio` | MinIO / S3-compatible listen API | A/P | not for AWS S3: use S3 notifications to SNS or SQS |
| `mns` | Alibaba Cloud MNS | LB | |
| `mqtt` | MQTT | A/P | |
| `nats` | NATS subject | A/P | `queue`; `maxReconnects` is master-only |
| `nsq` | NSQ | A/P | |
| `pubSub` | GCP Pub/Sub | A/P | |
| `pulsar` | Pulsar | A/P | |
| `redis` | Redis pub/sub | A/P | secret `url` is master-only |
| `redisStream` | Redis streams | A/P | secret `url` is master-only |
| `resource` | Kubernetes objects | A/P | `group`, `version`, `resource`, `eventTypes` ADD/UPDATE/DELETE |
| `sftp` | SFTP poll | A/P | `pollIntervalDuration` |
| `slack` | Slack | LB | `signingSecret` |
| `sns` | AWS SNS over HTTP(S) | LB | `topicArn`, `validateSignature`, public webhook URL |
| `sqs` | AWS SQS | LB | `queue`, `jsonBody`, `dlq`, `roleARN`, `queueAccountId` |
| `storageGrid` | NetApp StorageGRID | LB | webhook |
| `stripe` | Stripe | LB | `createWebhook`, `apiKey`, `eventFilter` |
| `webhook` | generic HTTP | LB | `port`, `endpoint`, `method`, `authSecret`, `maxPayloadSize` |

## Common fields

- `filter.expression` (most types): drops events **before** publishing, evaluated on the event data; `-` in top-level keys becomes `_`. A filtered or unevaluable event counts as handled (for SQS the message is deleted). Sensor filters keep the event on the bus; prefer them unless volume requires source filtering.
- `jsonBody: true` (queue types): embed the message as JSON rather than base64 bytes, needed for `dataKey: body.x`.
- `metadata`: static key/values copied into the event data.
- `spec.template`: pod settings, `serviceAccountName`, env, volumes. `spec.replicas`: default 1; 0 is **master-only**.

## Calendar catch-up

```yaml
spec:
  template:
    serviceAccountName: calendar-state   # configmaps get/create/update
  calendar:
    nightly:
      schedule: "0 2 * * *"
      timezone: "UTC"
      persistence:
        catchup: {enabled: true, maxDuration: 1h}
        configMap: {name: nightly-state, createIfNotExist: true}
```

Without persistence, schedules missed while the pod was down are not replayed.

## Resource source

```yaml
spec:
  template:
    serviceAccountName: wf-watcher    # list, watch on the resource
  resource:
    failed:
      namespace: ci
      group: argoproj.io
      version: v1alpha1
      resource: workflows
      eventTypes: [UPDATE]
      filter:
        afterStart: true
        labels:
          - {key: workflows.argoproj.io/phase, operation: "==", value: Failed}
```

`filter.labels` and `filter.fields` are server-side watch selectors. An object can emit several UPDATE events while it matches.
