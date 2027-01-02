# Data processing pipelines

Run a pipeline as a service: end-to-end SLOs, safe reprocessing, staged change and a plan for late or wrong data.

## Key ideas
- Prefer late output to wrong output: stall on missing input rather than publish partial results.
- Measure freshness and correctness end to end. Per-stage checks can all pass while the result is wrong. Measure cost and resource use per stage.
- Periodic batch pipelines work at first, then break with growth: overlapping or late runs, uneven or hanging chunks, restarts that lose all progress, thundering herds of workers, several pipelines peaking together on a shared resource, and metrics only reported on completion.

## Batch or streaming
The 2016 book advises that work which is, or will become, continuous should not run as a periodic job. The 2018 workbook is more even: choose from latency, correctness and operating needs, preferring an API that can do both, and managed tooling where it fits. Prefer the later view.

## SLOs
| Type | Form |
| --- | --- |
| Freshness | X% processed within Y; oldest data no older than Y; last successful run within Y |
| Correctness | Golden test data compared in production; share of bad outputs per period |
| Delivery (event systems) | Timeliness, completeness (published versus delivered), share misfiled into the wrong time bucket |
| Priority | Tighter targets for high-priority data, processed first under constraint |

## How to apply
- Make writes idempotent, or use two-phase mutation: stage proposed changes, validate, then apply. With idempotent writes, exactly-once is often unnecessary.
- Checkpoint progress; use leases and unique output names so stale workers cannot commit.
- Quarantine poison records; allow skipping a bad input or customer by flag.
- Split hot work dynamically; restructure keys and reduce lock contention.
- Ship small single-purpose pipelines on shared libraries, so metrics and alerts are uniform.
- Prototype, run about 1% of production data outside production, stage with representative data, diff against known good output, canary (dry run without writes, or a slice of data), then roll out with a ready rollback.
- Document a system diagram with links, routine procedures, and a playbook per alert.
- Decouple ingestion from processing with a durable queue so each fails separately.
- Plan capacity and quota even with autoscaling, and cap it: CPU burnt without useful work scales without limit.
- Least privilege per stage; avoid personal data in temporary storage; set retention limits.
- Design for losing a dependency or region and rehearse it.

## Failure playbook
| Symptom | First moves |
| --- | --- |
| Late data | Tell consumers; check sink refusals, quotas, hot ranges; do not let downstream run on partial input; shed low priority |
| Corrupt data | Stop further bad writes, roll back binary or config, drain the bad region, restore or selectively reprocess |

## Maturity check
Score 1 (ad hoc) to 5 (continuously improving) on failure tolerance, scalability, monitoring and debugging, ease and transparency, and testability; fix the lowest.

## Watch out for
- Autoscaled or enlarged workers can overload storage and other downstreams.
- Single-region pipelines simply stop; a failed manual failover prolongs the outage and can leave jobs processing stale data.

## Since publication (not from the sources)
- Modern table formats and stream processors offer transactional commits and replay; exactly-once still ends at external side effects, so idempotency remains necessary there.

## Related
[periodic-scheduling](periodic-scheduling.md), [data-integrity](data-integrity.md), [distributed-state](distributed-state.md), [slo](slo.md), [canarying](canarying.md), [managing-load](managing-load.md)

## Sources
- https://sre.google/sre-book/data-processing-pipelines/
- https://sre.google/workbook/data-processing/

_Created using Anthropic Claude._
