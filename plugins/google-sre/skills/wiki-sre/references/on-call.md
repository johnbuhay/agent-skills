# On-call

Being reachable to respond to production problems within an agreed time, organised so it stays sustainable.

## Key ideas
- On-call covers paging events first, then (in working hours) vetting changes and lower-priority alerts.
- Reliability must not be bought with the responder's health. Time is budgeted: at least half on engineering, at most about a quarter on on-call, the rest other operational work.
- Response time follows user impact, not habit: about 5 minutes for user-facing critical services, about 30 for less urgent ones, and a ticket for things that can wait for working hours.
- Load budget: at most 2 incidents per 12-hour shift, because one incident with its follow-up costs about 6 hours. An incident is one problem, however many alerts it fires. The typical shift should be quiet.
- Too little on-call is also harmful. Each person should be on at least once or twice a quarter, topped up with drills.

## How to apply
### Staffing and shape
- The 2016 book gives 8 as the single-site minimum (primary plus secondary, week-long shifts) and 6 per site for two sites. The 2018 workbook (preferred) says a 24/7 rotation needs at least 8 at one site or 5 per site, plus one spare for leave or attrition, so 9 and 6.
- Where a rotation sees a page or more a day, keep shifts to 12 hours; 24 hours without a break is not sustainable. Follow-the-sun avoids nights; without it, split day and night between two people.
- Run primary and secondary, and say what the secondary does. Two sister teams can back each other up.
- Schedule with a tool that honours preferences and fairness and does not reshuffle published shifts. Allow peer-reviewed swaps, breaks from the rotation and part-time patterns. Compensate out-of-hours work.

### Onboarding
Practice checklist (drain, rollback, block traffic, add capacity, dashboards, architecture), deep dives, shadowing, then primary with the previous owners as backup. Run Wheel of Misfortune role-plays. At shift start read the handoff; at the end write one. See [training and onboarding](training-and-onboarding.md).

### Reducing pager load
| Driver | Lever |
|---|---|
| Bugs already in production | Simplify, update dependencies, load and failure testing |
| New bugs | Canary, better tests, roll back then fix then roll forward, automate manual changes |
| Slow identification | Alerts linked to consoles and playbooks, searchable change log, small releases |
| Slow mitigation | Rollback, feature flags, drain |
| Alerting | Only actionable, symptom-based pages; group duplicates; review each new page |
| Weak follow-up | A tracking bug per page; fix the class of problem, not the instance |

- Trial a new page without paging anyone (about a week, covering a release and a peak), estimate how much budget it will use, and approve it as a team.
- Link every page to a bug, then rank bugs by the pages they cause. A 21-day trailing average of pager load is a useful trend line, with a ticket to leads at a warning threshold.
- A playbook entry per alert should give severity, impact, checks and mitigations. Agree the minimum structure; if it is a fixed command list, automate it.

### When load stays too high
Set measurable recovery goals in planning, borrow an experienced SRE, agree shared targets with developers, and as a last temporary resort hand some or all paging back to them. See [operational overload](operational-overload.md) and [toil](toil.md).

## Watch out for
- Stress pushes people into guessing, for example assuming today's page has last week's cause. Clear escalation paths, an [incident process](incident-management.md) and a blameless culture counter it.
- Closing a page as transient or self-healed. Add logging or monitoring so the next occurrence explains itself.
- A team ignoring "known duplicate" pages, or ops and developers splitting over who owns follow-up.

## Related
[incident management](incident-management.md), [emergency response](emergency-response.md), [alerting on SLOs](alerting-on-slos.md), [interrupts](interrupts.md), [engagement model](engagement-model.md)

## Sources
- https://sre.google/sre-book/being-on-call/
- https://sre.google/workbook/on-call/
- https://static.googleusercontent.com/media/sre.google/en//pdf/Anatomy_Of_An_Incident.pdf
- https://static.googleusercontent.com/media/sre.google/en//pdf/45765.pdf

_Created using Anthropic Claude._
