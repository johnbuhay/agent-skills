# Risk and availability
Reliability is a level of risk chosen on cost and user need, then designed for with simple arithmetic.

## Key ideas
- Each extra nine costs far more (redundancy and forgone features) and gives users less, since their devices and networks fail more often.
- Aim to be reliable enough and not much more.
- Time-based availability = MTTF / (MTTF + MTTR). Request-based = good / total; better for partially-up, distributed or uneven-traffic systems, and for batch work (records).

## Allowed full outage
| Target | 28 days | 30 days | 90 days | year |
|---|---|---|---|---|
| 99% | 6h43m | 7h12m | 21h36m | 3.65d |
| 99.5% | 3h22m | 3h36m | 10h48m | 1.83d |
| 99.9% | 40m | 43m | 2h10m | 8h46m |
| 99.95% | 20m | 22m | 65m | 4h23m |
| 99.99% | 4m | 4m19s | 13m | 53m |
| 99.999% | 24s | 26s | 78s | 5m15s |

Partial failure stretches these: at 10% errors the allowance is ten times longer.

## Choosing a target
Ask: what users expect; whether revenue depends on it; paid or free; competitors; consumer or enterprise; lifecycle stage (fast-changing products may accept less). Which failure is worse, steady trickle or one big outage, and are some failures (data exposure) intolerable enough to justify taking the service down? Is planned downtime acceptable?

Cost test: value of the gain is about revenue x availability gain. 99.9 to 99.99 on 1M revenue is worth about 900; spend less than that.

Infrastructure has mixed users: offer explicit tiers (low latency versus throughput) at different costs.

## Dependencies
- You cannot exceed what your critical dependencies allow. Rule of thumb: each critical dependency needs one more nine than you.
- With N unique critical dependencies, split the dependency share of the budget N ways. Count each once however deep; do not add a nine per layer.
- Worked case: 99.99% yearly = 53 min. Five dependencies at 99.999% take 26, leaving 27. One full and three 20%-scope outages = 1.6 full-outage equivalents, so about 17 min each to detect and recover (for example 2 detect, 5 respond, 10 mitigate).
- If a dependency is too weak: add mitigation, or lower your published target and tell consumers.

## Levers
Fewer outages (testing, design review, staged rollout); smaller scope (shards, isolation, degradation); faster recovery (detection, one-step rollback, practice). Trade between them.

Reduce critical dependencies: remove single points of failure, make calls asynchronous, cache, fail over automatically (waiting for a human usually spends the budget), and decide per case whether to fail open or closed.

## Watch out for
- Redundancy maths assumes independence. Three 99.9% copies are not nine nines; shared control planes, software and networks correlate failures.
- Check frequency x duration against the budget: three full 20-minute outages a year (60 min) already break 99.99% (53 min).

## Related
[slo](slo.md), [error-budgets](error-budgets.md), [cascading-failures](cascading-failures.md), [canarying](canarying.md), [non-abstract-design](non-abstract-design.md)

## Sources
- https://sre.google/sre-book/embracing-risk/
- https://sre.google/sre-book/availability-table/
- https://static.googleusercontent.com/media/sre.google/en//pdf/calculus_of.pdf
- https://static.googleusercontent.com/media/sre.google/en//static/pdf/art-of-slos-handbook-a4.pdf

_Created using Anthropic Claude._
