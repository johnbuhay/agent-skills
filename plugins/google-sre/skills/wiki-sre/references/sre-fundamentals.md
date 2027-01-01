# SRE fundamentals
SRE treats operations as a software problem, run by engineers against agreed reliability targets.

## Key ideas
- Traditional operations grows staff with load and splits developers (who want change) from operators (who fear it). SRE removes the structural conflict.
- Reliability is a feature users need, but 100% is the wrong target. The target is a product decision; 1 minus the target is the error budget, spent on change.
- Operational work is bounded so engineering time remains; see [toil](toil.md) for the limits and how later guidance softens the 50% rule.
- Responsibilities: availability, latency, performance, efficiency, change management, monitoring, emergency response, capacity planning.
- Product teams own their services by default; SRE is a shared, selective engagement and can be withdrawn.

## Tenets and practices
| Area | Core advice | Page |
|---|---|---|
| Monitoring | Software interprets; output is a page (act now), a ticket (act in days) or a log | [monitoring](monitoring.md) |
| Emergencies | Reduce time to repair; playbooks gave about 3x better repair time than improvising | [emergency-response](emergency-response.md) |
| Change | About 70% of outages came from changes: roll out progressively, detect fast, roll back first | [canarying](canarying.md) |
| Capacity | Forecast organic and launch demand, load test, provision for one planned plus one unplanned loss (N+2) | [managing-load](managing-load.md) |
| Failure | Reject implausible input and keep last good state; degrade, shed load, back off with jitter | [handling-overload](handling-overload.md) |
| Learning | Blameless postmortems, also for incidents that never paged | [postmortems](postmortems.md) |

## SRE and DevOps (2018, later view)
The 2016 book calls DevOps possibly a generalisation of SRE ideas; the 2018 workbook is firmer: DevOps is a broad philosophy (no silos, failure is normal, small changes, tools plus culture, measure) and SRE a concrete, opinionated implementation of it, with SLOs driving decisions. Both need shared tooling, shared ownership, blamelessness and sensible incentives. Renaming a team changes nothing.

## Conditions for adoption
- Management backs the limits (for example a release freeze on an exhausted budget).
- Do not reward only launches or only reliability; numeric targets get gamed.
- Give SREs parity of pay and standing, freedom to move, and authority to change code.
- Mix software and systems skills.
- Smaller organisations can adopt pieces; formally recognising who already does this work is a start.

## Watch out for
- Google's scale, uniform stack and org design do not transfer directly; adapt the principle, not the mechanism.
- If playbooks and automation make incidents rare, people fall out of practice. Run drills.
- Team sizes differ by source and context (the 2016 best-practice list says at least eight on a single-site rotation, or six per site with two sites); check [on-call](on-call.md).

## Since publication (not from the sources)
The source site advertises a rewritten second edition of the SRE book (covering current practice, including the effect of AI on production). These notes do not include it, so check it before relying on anything that may have changed.

## Related
[error-budgets](error-budgets.md), [slo](slo.md), [risk-and-availability](risk-and-availability.md), [toil](toil.md), [simplicity](simplicity.md), [engagement-model](engagement-model.md), [adoption-roadmap](adoption-roadmap.md)

## Sources
- https://sre.google/sre-book/introduction/
- https://sre.google/sre-book/preface/
- https://sre.google/sre-book/service-best-practices/
- https://sre.google/workbook/how-sre-relates/
- https://sre.google/in-conversation/

_Created using Anthropic Claude._
