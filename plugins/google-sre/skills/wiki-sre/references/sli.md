# Service level indicators (SLIs)
An SLI is a measure of how good users find a service, best expressed as good events divided by valid events.

## Key ideas
- One form for every SLI, good / valid, from 0% to 100%. Shared tooling, alert rules and budget sums then take the same three inputs: numerator, denominator, threshold.
- Two layers. The specification says what outcome matters to users. The implementation says which events count, how success is judged and where it is recorded. One specification can have several implementations that differ in quality, coverage and cost.
- Scope is a choice: exclude events from the denominator (invalid) or count them in the numerator (good).

## Standard definitions
Fix defaults once and reuse them as templates, so each SLI states only what differs: averaging interval, scope (cluster, region), measurement frequency, which requests count, where the data comes from, and what latency is timed to (for example last byte).

## SLI menu
| System shape | SLI | Good event |
|---|---|---|
| Request/response | availability | served successfully |
| Request/response | latency | served faster than a threshold |
| Request/response | quality | served without degradation (cheap fallbacks, missing optional backends) |
| Data processing | freshness | data updated more recently than a threshold |
| Data processing | coverage | record or job that should have run did, successfully |
| Data processing | correctness | output matches a known-right answer |
| Data processing | throughput | unit of time in which processing rate was above a floor |
| Storage | durability | written record can still be read |

## Where to measure (farthest from the user first)
| Source | Good for | Weakness |
|---|---|---|
| Server logs | backfilling, complex success logic, session reconstruction | too slow to page on; misses requests that never arrived |
| Application metrics | cheap to add | same blind spot; multi-request journeys are hard |
| Load balancer metrics | usually already exist; least effort to start | blind to data pipelines and journey-level success |
| Synthetic probes | whole journey, catches wrong content and unreachable service | not real users; corner cases; needs frequent probing for tight targets |
| Client instrumentation | closest to real experience, sees third parties | noisy, delayed, costly, needs user consent |

A common pairing: load balancer SLIs per endpoint plus one synthetic check of the whole journey.

## How to apply
1. Pick the SLI type from the menu for one user journey.
2. Write the specification, then decide validity, success rule and measurement point.
3. Start with what can be measured now (existing logs or load balancer), and improve later.
4. Keep to roughly 3-5 SLIs per journey.
5. Walk the journey looking for failures the SLI would not see.
6. Check the signal: its normal range and its failing range should be clearly apart.

## Combining and separating
- Endpoints with very different request rates swamp each other. Either measure them separately, or give each its own SLI and count a minute as good only if all meet their targets (a "bad minute" SLO).
- Where probe traffic is as large as real traffic, tag it (for example by user agent) and exclude it from the real-user SLI; alert on the probe over a short window and prioritise on the real-user logs over a long one.
- Size short probe windows to the sample: one launch every 10 s is 4,320 in 12 hours, so a 99.8% target tolerates about 8 failures and ignores isolated blips.

## Watch out for
- Status codes lie. A truncated page or empty result can return 200; add a content check.
- Decide 4xx deliberately. Counting them usually buries server faults in client noise; some (429) may be real failures. A bug that wrongly returns 4xx then needs a probe to catch it.
- Time failed requests separately: fast errors flatter latency, slow errors are worse than fast ones.
- A latency metric reported only on completion hides work that is still stuck; count it late as soon as the threshold passes.
- Correctness checks must not reuse the logic that produced the data. Use curated inputs with known outputs, or an independent reconciliation.
- Coverage needs an outside count of what should have been processed.
- Averages and utilisation are poor SLIs; use thresholds, ratios and percentiles. Users do not care about CPU. A mean can stay flat while the slowest 5% get far worse.
- Do not assume latencies are normally distributed, and note that the averaging interval hides bursts (200 requests every other second averages 100 per second).
- Correctness matters for every system, even where the data's owners, not SRE, are responsible for it.
- A few representative indicators beat many.

## Since publication (not from the sources)
- On a service mesh, Envoy/Istio request metrics at the gateway are a practical load-balancer-level source. Choose the reporter side deliberately, since client-side and server-side reports disagree when requests never arrive.

## Related
[slo](slo.md), [monitoring](monitoring.md), [product-focused-reliability](product-focused-reliability.md), [slo-workshop](slo-workshop.md)

## Sources
- https://sre.google/sre-book/service-level-objectives/
- https://sre.google/workbook/implementing-slos/
- https://static.googleusercontent.com/media/sre.google/en//static/pdf/art-of-slos-handbook-a4.pdf
- https://static.googleusercontent.com/media/sre.google/en//static/pdf/art-of-slos-howto-a4.pdf
- https://sre.google/sre-book/monitoring-distributed-systems/

_Created using Anthropic Claude._
