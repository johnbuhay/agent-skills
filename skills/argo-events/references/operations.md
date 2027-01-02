# Operations

## Install (mutating)

```bash
kubectl create namespace argo-events
kubectl apply -n argo-events -f https://github.com/argoproj/argo-events/releases/download/v1.9.14/install.yaml
# optional validating webhook
kubectl apply -n argo-events -f https://github.com/argoproj/argo-events/releases/download/v1.9.14/install-validating-webhook.yaml
```

`namespace-install.yaml` runs the controller with `--namespaced`; add `--managed-namespace <ns>` to watch another one. Then apply an EventBus per namespace (authoring.md). The Helm chart in argo-helm is community-maintained; check its `appVersion`.

Controller flags: `--namespaced`, `--managed-namespace`, `--leader-election` (default true), `--metrics-port` (7777), `--health-port` (8081). NATS versions and images are listed in ConfigMap `argo-events-controller-config`.

## EventBus objects (name `default`)

StatefulSet `eventbus-default-js`, Service `eventbus-default-js-svc`, ConfigMap `eventbus-default-js-config`, Secrets `eventbus-default-js-server` (includes the store encryption key) and `eventbus-default-js-client-auth`. Ports: 4222 client, 6222 cluster, 8222 monitor, 7777 metrics. Back up the server Secret with the volumes; do not print it.

Read-only JetStream state:

```bash
kubectl -n $NS port-forward pod/eventbus-default-js-0 8222:8222
curl -s 'localhost:8222/jsz?streams=true&consumers=true'   # messages, pending, ack pending
curl -s localhost:8222/healthz
```

PodDisruptionBudget (not created for you):

```yaml
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata: {name: eventbus-default}
spec:
  maxUnavailable: 1
  selector:
    matchLabels: {controller: eventbus-controller, eventbus-name: default}
```

## HA

| Component | How |
|---|---|
| Controller | replicas plus leader election; timing via `LEADER_ELECTION_LEASE_DURATION`, `_RENEW_DEADLINE`, `_RETRY_PERIOD` (since v1.9.11; 15s/10s/2s) |
| EventBus | 3 or more replicas, persistence, zone anti-affinity, PDB |
| EventSource | `spec.replicas: 2+`; LB or A/P by type (eventsources.md) |
| Sensor | `spec.replicas: 2+` is A/P on JetStream/STAN, active-active on Kafka (needs enough partitions) |

Set `spec.replicas`; do not scale the generated Deployment. A/P election uses the NATS bus by default, Kubernetes Leases with a Kafka bus or annotation `events.argoproj.io/leader-election: k8s`; then the pod ServiceAccount needs `coordination.k8s.io` `leases` get, create, update. Env defaults for these pods are 5s/2s/1s.

Multi-region: each cluster has its own EventBus; there is no built-in replication. Two active regions consuming the same queue or calendar will both act, so decide per source which region is active.

## Metrics

All pods serve `:7777/metrics`. Labels include `namespace` plus those below. Duration metrics are summaries (`_sum`, `_count`), not histograms.

| Metric | Labels |
|---|---|
| `argo_events_event_service_running_total` (gauge) | `eventsource_name` |
| `argo_events_events_sent_total` | `eventsource_name`, `event_name` |
| `argo_events_events_sent_failed_total` | same |
| `argo_events_events_processing_failed_total` | same |
| `argo_events_event_processing_duration_milliseconds` | same |
| `argo_events_action_triggered_total` | `sensor_name`, `trigger_name` |
| `argo_events_action_failed_total` | same |
| `argo_events_action_retries_failed_total` | same |
| `argo_events_action_duration_milliseconds` | same |

```promql
sum by (namespace, sensor_name, trigger_name) (increase(argo_events_action_failed_total[10m])) > 0
sum by (namespace, eventsource_name) (rate(argo_events_events_sent_failed_total[5m])) > 0
argo_events_event_service_running_total == 0
sum(rate(argo_events_action_duration_milliseconds_sum[5m])) / sum(rate(argo_events_action_duration_milliseconds_count[5m]))
```

A scrape relabel can rename the `namespace` label to `exported_namespace`; check your Prometheus. Scrape config: `docs/metrics.md`. Also alert on consumer pending counts from the NATS exporter and on pod restarts.

## Logs

Env `LOG_LEVEL`: `debug`, `info` (default), `warn` (since v1.9.11), `error`, set in `spec.template.container.env`. `debug` logs full event payloads.
