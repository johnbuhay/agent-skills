# Lessons learned

Cross-cutting lessons from two decades of Google SRE and from other high-reliability industries.

## Two decades (later source)
1. Match the risk of a mitigation to the severity of the outage; a risky fix can make it far worse.
2. Test recovery paths and emergency levers before you need them.
3. Canary every change, configuration included.
4. Before a risky action, know the single simple control that reverses it, for every dependency.
5. Unit tests are not enough; integration and cold-start tests must follow real usage paths.
6. Keep backup communication channels that do not depend on what is broken, and test them.
7. Design degraded modes on purpose.
8. Test both resilience (surviving faults) and recovery (returning from full shutdown); tabletop exercises count.
9. Automate clear-signal mitigations; it is sometimes better to restore users first and find root cause after.
10. Roll out often; long gaps make compatibility hard to reason about, as with removing a field a slow component still reads.
11. One hardware model or version everywhere is a single point of failure.

## Other industries (2016 book)
Profiled fields include defence, aviation, medicine, nuclear, telecom, manufacturing, finance and lifesaving.

| Theme | What they do | Takeaway |
|---|---|---|
| Preparedness | Live drills or high-fidelity simulation, depending on the cost of failure; certification; defence in depth; spare mobile capacity | Rehearse, weekly in some fields |
| Learning | Formal corrective action, often regulator-driven; near-miss reporting | Review near misses, not only outages |
| Automation | Mixed: some automate anything needing fast response, others keep human chains because errors spread fast | Automation amplifies both speed and mistakes |
| Decisions | Some freeze what works and follow binders; some separate traders from a team that can halt trading | Decide in advance the basis, inputs and assumptions; data over seniority |

Software services can take more velocity risk than life-critical fields, which is what an error budget prices. See [error-budgets](error-budgets.md).

## How to apply
- For each critical service list: the reversal control, the degraded mode, the recovery procedure and its last test date, and the backup channel.
- Add a near-miss entry to the postmortem process.
- In change review, ask what is global, what is canaried, and how long mixed versions coexist.

## Watch out for
- The 2016 book praises automation and speed; the later list adds that mitigation itself needs risk judgement and prior testing. Our reading: automate only mitigations with a clear trigger and a tested reversal.
- Playbook-only response suits slow-changing systems; fast-changing ones need reasoning as well.

## Since publication (not from the sources)
In Kubernetes and Istio fleets, lesson 3 also covers mesh policy, CRD and controller upgrades, and lesson 11 covers running one node image or add-on version in every cluster.

## Related
[emergency-response](emergency-response.md), [canarying](canarying.md), [testing-for-reliability](testing-for-reliability.md), [release-engineering](release-engineering.md), [cascading-failures](cascading-failures.md), [handling-overload](handling-overload.md), [postmortems](postmortems.md), [communication](communication.md)

## Sources
- https://static.googleusercontent.com/media/sre.google/en//pdf/LessonsLearnedFromTwoDecades.pdf
- https://sre.google/resources/practices-and-processes/twenty-years-of-sre-lessons-learned/
- https://sre.google/sre-book/lessons-learned/

_Created using Anthropic Claude._
