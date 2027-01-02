# Monitoring
Collecting and using data about a system to alert, diagnose, display, plan and compare changes.

## Key ideas
- A page interrupts a person. It should be urgent, actionable, tied to real or imminent user harm, and need thought. Rote response means automate it.
- Page on symptoms (what is broken); use causes (why) for diagnosis. One layer's symptom is another's cause.
- Black-box checks see what users see and report present failures. White-box data sees internals, imminent trouble and retry-masked faults. Use mostly white-box, plus some black-box.
- Keep the alert path simple enough that the whole team understands it. Complex dependency rules and self-learning thresholds age badly.

## Golden signals
Latency (successes and failures separately), traffic, errors (explicit, wrong content, or too slow), saturation (the tightest resource; degradation begins before 100%, and rising p99 is an early warning).

## Metrics and logs
Metrics: near real time, aggregated; use for alerts and dashboards. Logs: detailed, delayed; use for root cause and precise reports. To alert on a log event, increment a counter. High-cardinality identifiers belong in logs.

## How to apply
- Prefer counters to gauges; rates survive missed scrapes. Aggregate by summing rates, then take ratios.
- Record latency as histograms with roughly exponential buckets; means hide the tail.
- Match resolution to the goal; sample finely on the host and aggregate if needed.
- Treat monitoring configuration as code: review, tests, shared rule libraries, a standard baseline for every new service.
- Keep collection, storage, alerting and dashboards loosely coupled.
- For debugging SLO alerts, show: version and config changes, each direct dependency's rate, errors and latency, resource saturation, and traffic by status including quota rejections.
- Test three layers: the metric changes as expected, rules produce the expected alerts, alerts route to the right place. Synthetic time series make this possible.
- Data staler than about 4-5 minutes hampers incident response.

## Review questions for a new alert
Is it otherwise undetected? Can it be benign, and can that case be filtered? Can someone act now, or can it wait or be automated? Will someone else be paged for the same thing?

## Housekeeping
Delete rules that rarely or never fire and signals no dashboard or alert uses. Prefer a dashboard to email alerts. Review page volume regularly with management. A short, deliberate relaxation of a target can buy time for a real fix (the book's Bigtable case); a tolerated hack can also bury one.

## Sources disagree
The 2016 book's alerting example uses a ratio threshold with a minimum duration. The 2018 workbook replaces that with burn-rate alerts for SLOs; see [alerting-on-slos](alerting-on-slos.md). The book's Borgmon details are historical; Prometheus carries the same model.

## Since publication (not from the sources)
OpenTelemetry has superseded OpenCensus, and tracing is now a routine third source. Prometheus native histograms reduce bucket planning.

## Related
[sli](sli.md), [alerting-on-slos](alerting-on-slos.md), [on-call](on-call.md), [troubleshooting](troubleshooting.md), [toil](toil.md)

## Sources
- https://sre.google/sre-book/monitoring-distributed-systems/
- https://sre.google/sre-book/practical-alerting/
- https://sre.google/workbook/monitoring/

_Created using Anthropic Claude._
