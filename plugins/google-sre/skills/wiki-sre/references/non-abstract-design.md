# Non-abstract large system design (NALSD)

Design a system by iterating from a whiteboard idea to concrete counts of machines, disks and bandwidth, checking failure behaviour at every step.

## Key ideas
- Deferring reliability during design is like accepting fewer features at a higher cost.
- "Non-abstract" means every box in the diagram must run on real hardware with finite RAM, IOPS, network and latency.
- Sound assumptions and visible reasoning matter more than the final numbers.
- The design is judged against SLOs stated at the start (for example, a query latency target and a data freshness target). See [slo](slo.md).

## The questions, asked per iteration
| Phase | Question | What it tests |
| --- | --- | --- |
| Basic | Is it possible? | With unlimited resources, does any design meet the requirements without magic? |
| Basic | Can we do better? | Faster, smaller, simpler |
| Scale | Is it feasible? | Fits money, hardware and time; what must be distributed |
| Scale | Is it resilient? | Component, machine and datacenter loss |
| Scale | Can we do better? | Another pass |

The order is loose. A design that passes early questions can fail a later one; then replace the offending component and go round again.

## How to apply
1. Write requirements and SLOs, plus request rates and record sizes.
2. Start with one machine. It will usually fail, and the failure shows which resource binds first.
3. Estimate per resource: storage per day (rate x 86,400 x size), IOPS against per-disk capability, RAM footprint against per-machine RAM, network per flow.
4. Round generously and keep powers of ten to avoid unit mistakes.
5. Split components by how each is expected to grow, so they scale separately.
6. Shard on a key that is known before every read and write, so lookups go to one place.
7. Replicate shards on different machines, then across datacenters; use [consensus](distributed-state.md) where state must agree.
8. State the residual risk and whether the error budget covers it.

## Worked pattern (ad click-through example)
Two log streams (500k queries/s and 10k clicks/s, about 2 KB per record) must be joined, with dashboards under 1 s and data under 5 minutes old.

| Iteration | Outcome |
| --- | --- |
| One machine with a SQL database | Fails: about 100 TB/day, thousands of spinning disks for the write rate, and single points of failure |
| Periodic batch (MapReduce) | Fails freshness; small batches split a query from its click |
| Streaming joiner that looks up each click in a query store | Works; join work follows the smaller stream (clicks), though the full query stream must still be stored and indexed |
| Sharded and duplicated joiners | Scales and survives a machine loss; one datacenter still a single point of failure |
| Multi-datacenter with consensus | Meets requirements; commit latency of about 25 ms limits each sequential writer to about 40 operations/s, which fixes the shard count |

The lesson: each iteration's arithmetic names the next bottleneck (disk, then batch boundaries, then failure domain, then consensus latency).

## Watch out for
- Early assumptions dominate the result; record them so they can be challenged.
- Sizing only for steady state: leave headroom to drain a backlog after downtime or a spike.
- Retry-later logic for missing join inputs needs a time limit, and records dropped at the limit make the reported figures less accurate.
- The 40 operations/s figure assumes strictly one operation at a time. Batching and pipelining raise it (see [distributed-state](distributed-state.md)).

## Since publication (not from the sources)
- On cloud platforms, replace "machines" with instance types and add their limits: per-volume IOPS, per-instance network bandwidth, pod density, service quotas and cross-zone transfer cost.
- Spinning-disk, 1 Gbps and 64 GB figures are dated; redo the arithmetic with current hardware, since the method holds and the binding resource may change.

## Related
[load-balancing](load-balancing.md), [handling-overload](handling-overload.md), [cascading-failures](cascading-failures.md), [distributed-state](distributed-state.md), [data-pipelines](data-pipelines.md), [launches](launches.md), [simplicity](simplicity.md)

## Sources
- https://sre.google/workbook/non-abstract-design/
- https://sre.google/classroom/imageserver/ (workshop index only)
- https://sre.google/classroom/distributed-pubsub/ (workshop index only)

_Created using Anthropic Claude._
