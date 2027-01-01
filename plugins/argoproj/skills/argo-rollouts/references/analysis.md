# Analysis and experiments

Upstream: `docs/features/analysis.md`, `experiment.md`, `docs/analysis/*.md`.
Source: `analysis/analysis.go`, `metricproviders/`.

## Contents

Objects; where analysis runs; metric evaluation; Istio PromQL; providers;
experiments.

## Objects

- `AnalysisTemplate` (namespaced), `ClusterAnalysisTemplate` (referenced with
  `clusterScope: true`; the run is still created in the Rollout's namespace).
- `AnalysisRun`: one execution; phases Pending, Running, Successful, Failed,
  Error, Inconclusive.
- Templates merge: duplicate metric names or conflicting arg defaults are errors;
  templates may include other templates via `spec.templates`.

Manual run (creates objects; with a job metric it runs a Job):
`kubectl argo rollouts create analysisrun --from TEMPLATE -a service=web-canary`
(`--global` for a ClusterAnalysisTemplate).

## Where analysis runs

| Placement | Behaviour |
| --- | --- |
| `canary.analysis` | background; `startingStep` delays it; stopped at the end |
| `steps[].analysis` | blocks the step until it completes |
| `blueGreen.prePromotionAnalysis` | gates the Service switch |
| `blueGreen.postPromotionAnalysis` | failure switches back to the previous version |

Args: `value`; `valueFrom.podTemplateHashValue: Stable|Latest`;
`valueFrom.fieldRef.fieldPath` (Rollout metadata, status or pod template labels);
`valueFrom.secretKeyRef` (declared in the template). Reference as
`{{args.name}}`. Also per analysis: `dryRun`, `measurementRetention` (default 10
measurements kept), `analysisRunMetadata`; on an AnalysisRun, `ttlStrategy`.

## Metric evaluation

| Field | Default | Meaning |
| --- | --- | --- |
| `interval` | none | repeat period; absent = one measurement |
| `count` | 1 without interval, unlimited with | measurements to take |
| `initialDelay` | none | wait before the first |
| `successCondition`, `failureCondition` | none | expr-lang over `result` |
| `failureLimit` | 0 | fail when failures exceed it; `-1` disables |
| `inconclusiveLimit` | 0 | exceed it and the metric is Inconclusive |
| `consecutiveErrorLimit` | 4 | the fifth consecutive error makes it Error |
| `consecutiveSuccessLimit` | 0 (off) | succeed after N successes in a row |

- Only `successCondition`: anything else fails. Only `failureCondition`: anything
  else passes. Both: neither matched is Inconclusive. Neither: Inconclusive.
- Inconclusive pauses the Rollout; a person must promote or abort.
- Prometheus results are vectors: use `result[0]`, and `all(result, # < 1000)`
  for range queries. `NaN >= 0.95` is false.
- Terminating a run (manually or at end of rollout) counts as Successful unless a
  limit was already exceeded.
- `count` or `interval` shorter than the metric's scrape and rate window measures
  nothing new; delay with `initialDelay`.

## Istio PromQL

Confirm label values in your Prometheus first: scrape configs and telemetry
settings differ. Query only canary traffic, and use `reporter="source"` for
host-level splits so gateway and client errors count.

```yaml
apiVersion: argoproj.io/v1alpha1
kind: AnalysisTemplate
metadata: {name: success-rate}
spec:
  args:
    - {name: service}          # canary Service name
    - {name: namespace}
    - {name: prometheus, value: "http://prometheus.monitoring.svc:9090"}
  metrics:
    - name: success-rate
      initialDelay: 2m
      interval: 1m
      count: 10                # drop count only for background analysis
      failureLimit: 2
      successCondition: len(result) > 0 && !isNaN(result[0]) && result[0] >= 0.99
      provider:
        prometheus:
          address: "{{args.prometheus}}"
          query: |
            1 - (
              (sum(rate(istio_requests_total{reporter="source",
                  destination_service_name="{{args.service}}",
                  destination_service_namespace="{{args.namespace}}",
                  response_code=~"5.."}[2m])) or vector(0))
              /
              sum(rate(istio_requests_total{reporter="source",
                  destination_service_name="{{args.service}}",
                  destination_service_namespace="{{args.namespace}}"}[2m]))
            )
```

This fails when there is no traffic. To pass instead, use
`len(result) == 0 || isNaN(result[0]) || result[0] >= 0.99`, and then add a
request-rate metric so an idle canary cannot be promoted unnoticed.

p99 latency (milliseconds), same selectors:

```promql
histogram_quantile(0.99, sum by (le) (rate(
  istio_request_duration_milliseconds_bucket{reporter="source",
    destination_service_name="{{args.service}}",
    destination_service_namespace="{{args.namespace}}"}[2m])))
```

gRPC: errors are in `grpc_response_status`, often with `response_code="200"`.

**Subset-level** splits share one `destination_service_name`. Separate versions by
pod: pass `valueFrom.podTemplateHashValue: Latest` and match the pod label your
scrape config provides (ReplicaSet name is `<rollout>-<hash>`), for example
`reporter="destination", pod=~"web-{{args.hash}}-.*"`. Workload or version labels
derived from ephemeral metadata need checking before you rely on them.

## Providers

| Provider | Result and setup |
| --- | --- |
| `prometheus` | `query`, optional `rangeQuery {start,end,step}`, `timeout`, `headers`, `insecure`, `authentication` (sigv4, oauth2, basicAuth, google; the last two since v1.11) |
| Amazon Managed Prometheus | workspace URL as `address` plus `authentication.sigv4 {region, profile, roleArn}`; signing applies only to addresses containing `aps-workspaces` |
| `web` | GET/POST/PUT `url`, `body` or `jsonBody`, `jsonPath`, `headers`, `timeoutSeconds` (10) |
| `job` | Kubernetes Job; exit 0 passes. Image pull failures are Inconclusive since v1.10 |
| `datadog` | `apiVersion` v1 (default) or v2; `query` or `queries` + `formula`; secret `datadog` in controller namespace, or `secretRef` with `namespaced: true`; use `default(result, 0)` for empty |
| `newRelic` | NRQL; `result` is a map; `profile` secret; `accountId` override since v1.11 |
| `cloudWatch` | `metricDataQueries`, `interval` (5m); needs `AWS_REGION` and `cloudwatch:GetMetricData` |
| `wavefront` | `address`, `query`; secret `wavefront-api-tokens` |
| `influxdb` | Flux query; `profile` secret (default `influxdb`) |
| `graphite` | `address`, `query` |
| `skywalking` | GraphQL `query`, `address`, `interval` |
| `kayenta` | canary config, `threshold {pass, marginal}`, `scopes` |
| `plugin` | `plugin: {org/name: {...}}`, declared in `metricProviderPlugins` |

Web and non-JSON bodies: before v1.11 a non-JSON body was always Successful; from
v1.11 conditions are evaluated against the raw string.

Job placement env vars on the controller: `ARGO_ROLLOUTS_ANALYSIS_JOB_NAMESPACE`,
`ARGO_ROLLOUTS_ANALYSIS_JOB_KUBECONFIG`.

## Experiments

Short-lived ReplicaSets (optionally with Services) plus analyses: baseline versus
canary from equal, fresh pods.

```yaml
- experiment:
    duration: 30m
    templates:
      - {name: baseline, specRef: stable}   # add weight: 5 to send real traffic
      - {name: canary, specRef: canary}
    analyses:
      - name: compare
        templateName: mann-whitney
        args:
          - {name: baseline-hash, value: "{{templates.baseline.podTemplateHash}}"}
          - {name: canary-hash, value: "{{templates.canary.podTemplateHash}}"}
```

- Experiment pod hashes differ from the Rollout's, so their metrics stay separate.
- `weight` needs traffic routing (upstream lists Istio, ALB, SMI).
- Standalone `Experiment`: templates carry their own pod spec and selector;
  `requiredForCompletion: true` waits for that analysis. Without `duration` or
  such an analysis it runs until `spec.terminate: true`.
