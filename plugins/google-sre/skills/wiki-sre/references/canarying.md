# Canarying
A partial, time-limited deployment of a change, compared against an unchanged control, to decide whether to continue.

## Key ideas
- Tests and staging never match production; a canary limits how many users a surviving defect reaches.
- It applies to binaries, configuration, data sets and platform changes alike.
- It needs three things: a way to change only part of the population, a good/bad evaluation, and a release process that acts on the verdict.
- It asks "is the canary meaningfully worse than the control?", not "is the service healthy?". Watch SLOs as an absolute check too, since both populations can degrade together.

## Sizing risk
Budget consumed scales with the fraction of traffic exposed, the fraction of those requests that fail, and the time until rollback. A 20% failure rate on a 5% canary is 1% of all requests. Use the simplest model that answers the question, assuming the worst case.

## Population and duration
- Large and long enough to be representative: diverse traffic needs more, uniform traffic less.
- Include load: performance faults often appear only near peak.
- Fit release cadence; daily releases cannot have week-long canaries.
- Cover at least one full unit of work in batch or pipeline systems, and keep each work unit entirely in one pool.
- Run one canary at a time; overlaps confuse signals and operators.
- Use stages: tiny first, judged on unambiguous failures (crashes, errors); wider next, adding noisier signals.
- The book's rule of thumb is 0.1%, 1%, 10%, 100% over successive days, varying location. Treat it as a starting point, not a standard.

## Choosing metrics
- Start from SLIs. Rank by how directly each reflects user harm; keep to a few, at most about a dozen.
- Error ratio, latency and crashes usually beat CPU or memory, which often change harmlessly and cause false alarms.
- Metrics must be attributable to the change (process-level rather than whole-host) and labelled by population, or a small canary's failures vanish into the aggregate.
- The metric window must not exceed the canary duration; an hourly rate cannot judge a 30-minute canary.
- Client errors may need excluding, with a black-box probe to catch wrongly missing resources.

## Automated analysis (Google's Canary Analysis Service)
- The analyser only observes; the rollout tool changes production and acts on the verdict.
- A check is canary series, control series and a test producing pass or fail; any failing check fails the run. "No verdict" is normally handled like an unreachable analyser.
- Sensible defaults and few questions drove adoption. At least about five minutes of data was needed.
- Lessons: stable, sharply-breaking health metrics are rare; chasing a perfect setup makes rigid checks that block good releases and add toil; users distrust automation they cannot follow, so explain verdicts in plain terms. Repeated retries can teach an adaptive analyser to accept bad behaviour.
- Purely relative tests misbehave on near-zero values and tiny absolute changes.

## Watch out for
- Before/after comparison: time of day and week confound it.
- Shared backends or caches let the canary harm the control, or a client bounce between both.
- A failed canary may not be the change's fault; investigate, but do not just rerun until green.
- Blue/green is a before/after test unless traffic is split between both at once.
- Synthetic load and traffic mirroring help but are not canaries: state coverage is poor and side effects (billing, writes) can be dangerous.

The 2016 book calls the canary structured user acceptance rather than a true test, and more ad hoc than one; the 2018 workbook and paper treat it as a controlled A/B evaluation. Prefer the latter.

## Since publication (not from the sources)
Argo Rollouts and Flagger automate staged traffic shifting with metric gates, including with Istio weights. For low-traffic services, check there are enough requests to detect the failure rate you care about before trusting a pass.

## Related
[release engineering](release-engineering.md), [testing for reliability](testing-for-reliability.md), [launches](launches.md), [SLI](sli.md), [error budgets](error-budgets.md), [monitoring](monitoring.md), [data pipelines](data-pipelines.md)

## Sources
- https://sre.google/workbook/canarying-releases/
- https://static.googleusercontent.com/media/sre.google/en//pdf/canary_analysis.pdf
- https://sre.google/sre-book/testing-reliability/

_Created using Anthropic Claude._
