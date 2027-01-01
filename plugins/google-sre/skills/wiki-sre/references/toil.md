# Toil
Recurring operational work that leaves the service no better than before and grows as the service grows.

## Key ideas
- A task is more toil-like the more of these it has: done by hand, repeated, could be done by a machine or designed away, reactive (it arrives, you did not plan it), leaves no lasting improvement, and scales with traffic, users or fleet size. It is a spectrum, not a yes/no.
- Disliking a task does not make it toil. Meetings, planning, HR and reviews are overhead. Unpleasant one-off work with lasting value (pruning a messy alert config) is engineering.
- Running a script by hand is still toil: count the human's hands-on time.
- Judgment does not automatically exempt work. If a badly designed system keeps demanding judgment, answering it is toil until the design is fixed.
- Some toil is unavoidable and even pleasant in small doses. In quantity it causes burnout, attrition, stalled careers, slower delivery, and teaches partner teams to hand you more.

## Where it hides
| Source | Typical form |
|---|---|
| Ticket-driven processes | Access, quota, onboarding requests. Quiet because users do get served |
| Production interrupts | Freeing disk, restarting leaky processes, hand-tuning capacity |
| Release shepherding | Rollbacks, emergency patches, hand-edited release config |
| Migrations | "One-off" moves done by hand that repeat across many items |
| Capacity and cost work | Quota and limit reviews, event preparation, purchase and reservation handling |
| Opaque architectures | Diagnosing the same class of failure by hand, again |

## How much is acceptable
- 2016 book: cap operational work (which it treats loosely as toil) at 50% of each SRE's time, averaged over quarters. Surveys then put the average near 33%, with individuals from 0% to 80%, so look at the spread, not only the mean.
- On-call sets a floor. With one primary and one secondary week per cycle, a 6-person rotation spends at least 2/6 (33%) on it, an 8-person rotation 25%.
- 2018 workbook (preferred): 50% may not suit every organisation, but set some explicit upper bound. Roughly one third operations and two thirds project work is described as about right. The limit works as a guarantee of engineering time.
- Too little operational work is also a risk: people lose touch with the system.

## How to apply
1. Identify with the people who do the work.
2. Pick an objective unit (minutes, tickets, manual changes, hardware operations) and include context-switch cost.
3. Measure before, during and after. Automate the measuring.
4. Reduce. The workbook says to consider rejecting the task first and that removing toil at its source is best; otherwise batch, standardise, offer self-service or automate.
5. Use the SLO: work that would not affect the error budget may not need doing.
6. Get management backing, because toil projects cost capacity before they return it. Pairing them with a goal others care about (security, scale) helps.

For legacy systems the path runs: tolerate, wrap in APIs and monitoring, replace incrementally, retire with stragglers taking ownership. Stop new adoption first.

## Watch out for
- Automating a symptom removes the pressure to fix the cause. A log-filling bug is better fixed in the driver than truncated by a cleanup script.
- Automation also leaves behind what cannot be automated, which comes to dominate the team's work unless something else changes.
- Priority by hours saved alone undervalues morale, fewer human errors, security and faster response.

## Related
[automation](automation.md), [interrupts](interrupts.md), [operational-overload](operational-overload.md), [simplicity](simplicity.md), [on-call](on-call.md), [error-budgets](error-budgets.md)

## Sources
- https://sre.google/sre-book/eliminating-toil/
- https://sre.google/workbook/eliminating-toil/
- https://sre.google/workbook/part-II-practices/
- https://sre.google/workbook/how-sre-relates/

_Created using Anthropic Claude._
