---
name: prom-sample
description: >
  Sample Prometheus metric names and labels from Kubernetes resources (pods behind a service,
  deployment, statefulset or daemonset, or a Prometheus server) listed in a config profile, to
  decide what to monitor, chart in Grafana, or scale on with KEDA. Uses ops/scripts/prom-sample.py:
  the Kubernetes SDK finds the pod and kubectl port-forward carries the request. Use when the user
  wants to see what metrics a workload exposes, which labels they carry and how many values, how to
  query a counter or histogram, or to pick a KEDA scaler query or dashboard panels from real data.
argument-hint: "<profile> [--target NAME] [--match REGEX] [--out-dir DIR]"
---

# /prom-sample

Samples what real resources expose, using `ops/scripts/prom-sample.py` (docs: `docs/prom-sample.md`). The resources come from a **profile**, `config/prom-sample/<profile>.yaml`; start from `config/prom-sample/example.yaml`. Run everything from the workspace root.

```
ops/scripts/prom-sample.py PROFILE --list                          # targets, no cluster access
ops/scripts/prom-sample.py PROFILE --dry-run [--target NAME]       # validate, print the plan, no cluster access
ops/scripts/prom-sample.py PROFILE [--target NAME ...] [--match REGEX] [--out-dir DIR] [-v]
ops/scripts/prom-sample.py --selftest                              # parser and resolver checks, no cluster
```

## Rules

1. **You may run `--list`, `--dry-run` and `--selftest` yourself.** They need no cluster. A real sample opens a `kubectl port-forward` with the user's own cluster login, so **give the user the exact command to run** (with `--out-dir ops/investigations/<YYYY-MM-DD>-<topic>/samples`) and read the output files they point you to. If their login has expired the script says so; they refresh it, you do not.
2. **A new profile is a config edit, not a script edit.** Create `config/prom-sample/<name>.yaml` from `example.yaml`; check namespaces, resource names and ports with the user before they run it (`kubectl get svc,deploy -n <ns>`). **`context` is required** (the kubectl context of the cluster; ask the user for it, do not guess and do not read their kubeconfig). The script refuses the ambient current context unless run with `--current-context`, so never add that flag on your own. Unknown keys are rejected, so run `--dry-run` after every edit.
3. **Narrow the sample.** Use `include`/`exclude` in the profile or `--match` on the command line; envoy and istiod expose thousands of metrics. Start with the metric family the question is about.
4. **Report what the data shows, not what the metric name suggests.** Quote the type, the queryable name (`query as:`), the label names and their distinct counts. Say which labels are flagged `!` (high cardinality) and what that means for the use. Say which target or pod was sampled; one pod is a sample, not the fleet (`max_pods`).

## Turning the sample into a decision

- **Counter** (`*_total`): chart or alert on `rate(name[5m])`, summed by the labels you care about; never the raw value. **Gauge**: use directly, or `max`/`avg`. **Histogram**: `histogram_quantile(0.9, sum by (le, <labels>) (rate(name_bucket[5m])))`; keep `le` in the `sum by`. **Summary**: its `quantile` series are precomputed and cannot be aggregated across pods.
- **Dashboards:** pick labels with few, stable values as variables or breakdowns; a flagged high-cardinality label (a pod, IP or path) belongs in a drill-down, not in a legend or an alert group-by.
- **KEDA:** a `prometheus` scaler runs a PromQL query against a Prometheus server and needs it to return **one value**, so wrap it in `sum(...)` or `max(...)`, pick a threshold from a range query rather than the instant sample, and check the series exists in the server the scaler points at (sample that server with a `kind: prometheus` target; a pod's own `/metrics` only shows what the pod exposes). Other scalers (CPU, memory, a queue) may fit better than a request-rate metric.
- Say what you could not tell from a sample: rates, ranges and thresholds need the time series, not one scrape.
