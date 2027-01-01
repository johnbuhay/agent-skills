# Launches
A launch is any change users can see; a light, repeatable review catches the predictable ways it can fail.

## Key ideas
- Google's Launch Coordination Engineers (a consulting team inside SRE) reviewed designs, liaised across teams, drove open items and signed off.
- A good process is lightweight, robust, thorough, scalable and adaptable. These conflict, and teams bypass processes that cost more than they return.
- Offer a fast path for low-risk classes (for example, no new server binaries and under 10% more traffic).
- Checklist discipline: each question should be justified, ideally by a past failure; each action concrete and achievable. Prune it once or twice a year.
- Point teams at shared infrastructure (rate limiting, quotas, rollout tooling) so long checklist sections shrink to a single line.

## Checklist themes
| Theme | Ask |
|---|---|
| Architecture | request flow, latency classes, owners of every dependency; keep user traffic apart from batch |
| Capacity | expected peak and growth, promotion dates, fan-out per page view, lead times, redundancy (N+2 in the old checklist) |
| Failure modes | single points of failure, loss of machine, zone or dependency, including at startup; deadlines and load shedding |
| Clients | automatic sync, autosave, heartbeats; exponential backoff with jitter; client errors usually do not warrant a retry |
| Overload | behaviour past the limit, measured by load test |
| Operations | manual processes written down, monitoring of the service and of monitoring, backup and restore |
| Security | design and code review, abuse, access before launch |
| Externals | vendors, partners, deadlines and the fallback if missed |
| Rollout | ordered steps, owner per step, risk and contingency |

## How to apply
- Release in stages (subset, one region, all) with automatic rollback on failed validation.
- Ship dormant functionality and enable it with flags or server-controlled client configuration, so abort is a switch. Flags should support partial cohorts, independent revert and safe failure.
- Keep a kill switch for features that could take the service down.
- Load test: performance is rarely linear, and caches, garbage collection or costly error logging change behaviour near saturation. Some launch spikes have been up to 15 times the estimate.

## Capacity (2020 article)
- Provisioning answers "enough now"; planning answers "enough later". Forecast organic growth, launches and seasonal peaks, per component and region.
- Size each replica so peak is still served with the declared number of replicas down. More, smaller replicas make the same N+2 cheaper (the article's example: five cost a bit over half of three).
- Do not assume doubling CPU per instance doubles throughput; adding equal instances is safer. Verify by load test, including failover and cold cache.
- Set quotas toward backends, plan degradation and shedding, and alert when redundancy or forecast headroom is lost.

## Watch out for
- Checklist applied mechanically to an unfamiliar product (mobile clients cannot be fixed server-side quickly); return to the intent of each question.
- Launch review does not fix later scaling redesigns, growing toil or infrastructure churn.

The appendix checklist dates from about 2005; keep its questions, not its specifics. Google's production launch planning report was only an abstract here.

## Since publication (not from the sources)
Production readiness reviews are often automated as scorecards in service catalogues. In cloud estates, also check service quotas, autoscaling limits and IP capacity before a launch.

## Related
[canarying](canarying.md), [release engineering](release-engineering.md), [handling overload](handling-overload.md), [cascading failures](cascading-failures.md), [managing load](managing-load.md), [engagement model](engagement-model.md), [NALSD](non-abstract-design.md)

## Sources
- https://sre.google/sre-book/reliable-product-launches/
- https://sre.google/sre-book/launch-checklist/
- https://sre.google/resources/practices-and-processes/production-launch-planning/
- https://static.googleusercontent.com/media/sre.google/en//pdf/login_winter20_10_torres.pdf

_Created using Anthropic Claude._
