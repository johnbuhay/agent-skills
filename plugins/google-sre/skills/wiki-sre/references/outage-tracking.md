# Outage tracking

Recording every alert and grouping them into incidents, so patterns too small or too spread out for a postmortem become visible.

## Key ideas
- Improvement needs a baseline. Postmortems cover large events only; frequent small ones and cross-service issues hide between them.
- Two layers: an escalation system that requires acknowledgement and moves to the next contact after a timeout, and a tracker on top that keeps a copy of each notification for annotation and analysis. Google's internal examples are the Escalator and Outalator.
- Alerts are not incidents. Grouping them lets you count both and see alerts per incident.

## How to apply
- Capture passively from existing channels, so nobody has to change habits.
- Group related alerts into one incident, including across teams.
- Tag freely with light namespaces such as `cause:` and `action:`, plus ticket links; mark false positives. Let teams evolve their own vocabulary rather than forcing a fixed list.
- Flag the important annotations so the record stays readable.
- Use the same data for shift handoffs and weekly production reviews.

## Questions to answer
| Level | Question |
|---|---|
| Counting | Incidents per week or month, alerts per incident, pages per shift |
| Comparison | Is this normal for us, and compared with other services |
| Toil | Actionable versus non-actionable ratio; which service costs most |
| Cause | Which component or dependency drives the most incidents |

A shared view also speeds diagnosis: you can see another team's outage behind your alert, or notice a dependency team has not been paged and tell them. Non-paging "record only" entries can log privileged access or risky periodic jobs.

## Watch out for
- "Most incidents" may reflect over-sensitive monitoring or a misbehaving client, and says nothing about severity or cost to fix.
- Free-form tags pick up typos and vague entries; that is the accepted price of letting teams choose them.
- Publishing counts as targets discourages people from declaring incidents. Track user impact instead.

## Since publication (not from the sources)
Commercial on-call and incident tools (PagerDuty, incident.io and similar) provide much of this: acknowledgement, escalation, alert grouping and tagging. Building your own is rarely needed. In this workspace the `incident-report` skill and the PagerDuty plugins read that history.

## Related
[postmortems](postmortems.md), [on-call](on-call.md), [monitoring](monitoring.md), [toil](toil.md), [operational overload](operational-overload.md)

## Sources
- https://sre.google/sre-book/tracking-outages/
- https://static.googleusercontent.com/media/sre.google/en//pdf/Anatomy_Of_An_Incident.pdf

_Created using Anthropic Claude._
