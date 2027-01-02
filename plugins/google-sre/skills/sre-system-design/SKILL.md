---
name: sre-system-design
description: Design or review a system for reliability using non-abstract large system design - requirements and SLOs, capacity arithmetic (storage, IOPS, RAM, network, instances), failure domains, load balancing, load shedding, retries and deadlines, consensus and state, data recovery, pipelines and scheduled jobs. Use when asked to design a service or pipeline, review an architecture, LADR or design doc for resilience, size capacity or headroom, ask "what happens when this fails", check overload or cascading-failure risk, or plan autoscaling and shedding, even if "SRE" is not mentioned.
---

# SRE system design and review

Wiki pages named below belong to the `wiki-sre` skill (in its `references/` folder). If it is not installed,
follow this skill without them and say that the background was not read.

Turn a design into numbers and failure behaviour. Read only the wiki pages the question needs.

## Inputs
Ask for what is missing; if the user cannot say, state an assumption and mark it.
- What it does, its users, and which requests or data matter most.
- SLOs: availability, latency, freshness, correctness; recovery point and time.
- Load: average and peak rate, growth, read/write mix, record size, retention.
- Cost per request or measured capacity per instance, and how it was measured.
- Dependencies (critical or not), failure domains, budget and constraints.
- For a review: the design doc, manifests, config and dashboards. Read them; do not rely on the description.

## Procedure
1. Write requirements and SLOs first (`non-abstract-design` page).
2. Is it possible: simplest design that works ignoring limits. Can it be simpler?
3. Is it feasible: run the arithmetic below; name the binding resource; redesign around it.
4. Is it resilient: walk the failure table. For each row say what users see and what recovers it.
5. Design overload behaviour: criticality, shedding, retries, deadlines.
6. Iterate until the SLOs hold or the gap is stated, then report.

## Capacity arithmetic
Show each line with units; round up.
- Storage = write rate x 86,400 x record size x retention days x copies, plus index overhead.
- Network = rate x bytes, per flow, in both directions, including replication.
- Disk = operations per second against what a volume sustains.
- In-flight = arrival rate x latency; compare with thread, connection and memory limits.
- Instances = ceil(peak / tested per-instance capacity), then add redundancy (N+2), then check the loss of the largest failure domain.
- Sequential consensus writes per second = 1 / commit latency, before batching.
- Check quota, scale-up time and cost at the maximum.

## Failure and overload checks
| Question | Page |
| --- | --- |
| Instance, zone, region lost: is remaining capacity enough, including cold caches? | the `cascading-failures` page |
| Dependency slow, erroring or blackholed (test all three)? | the `cascading-failures` page |
| Offered load at 2x to 10x: what is shed first, does useful throughput hold? | the `handling-overload` page |
| Retries: how many layers, what budget, backoff with jitter? Worst-case multiplier? | the `handling-overload` page |
| Deadlines set and propagated? Queues bounded? | the `cascading-failures` page |
| Balancer: bad or draining tasks, fast errors attracting traffic, hot keys? | the `load-balancing` page |
| Do autoscaling, balancing and shedding fight? Bounds and kill switch? | the `managing-load` page |
| Who is leader, who holds locks, what happens in a partition? | the `distributed-state` page |
| Bad delete or corruption found weeks later: how is it restored, and was that tested? | the `data-integrity` page |
| Late or wrong pipeline data: stall, reprocess, idempotent? | the `data-pipelines` page |
| Scheduled job run twice, skipped or overlapping? | the `periodic-scheduling` page |
| Bad release or config: canary and rollback? | the `canarying` page, the `configuration` page |

Also use the `testing-for-reliability` page to plan proof and the `launches` page for go-live.

## Output template
```markdown
# <System>: reliability design review
Scope: <clusters/namespaces/regions> | Date: YYYY-MM-DD | Status: draft
## Verdict
<Meets SLOs / meets with changes / does not meet, and the main reason>
## Requirements and assumptions
| Item | Value | Source (measured, stated, assumed) |
## Design
<components, data flow, failure domains; diagram if it helps>
## Capacity
<calculations; binding resource; headroom after largest domain loss>
## Failure and overload behaviour
| Event | User impact | Protection today | Gap |
## Recommendations
| Priority | Change | Risk reduced | Cost | How to verify |
## Open questions and tests not yet run

_Created using Anthropic Claude._
```
Rank recommendations by user impact and likelihood; prefer the simplest change that closes the gap.

## Checks before handing over
- Every number is measured, sourced or labelled as an assumption; units are consistent.
- Claims about current behaviour come from config or telemetry that was read, not from intent.
- Untested protections are reported as untested.
- Keep the report in the chat unless asked to save it; then use `projects/<epic>/` or `ops/investigations/<name>/`, with cluster/namespace/region in the first line. Incident write-ups go to `ops/incidents/YYYY-MM-DD-<topic>.md`.
- Make no change to a cluster, and run no load or failure test, without the user's approval.

## Sources and licence
Ideas drawn from Google SRE materials (CC BY-NC-ND 4.0), restated in our own words for private use; not endorsed by Google. Source URLs are on each wiki page.

_Created using Anthropic Claude._
