# Communication and collaboration

Keep information flowing inside SRE, with developers and with customers, as deliberately as data flows through production.

## Production meeting
The SRE team and its partners build one shared picture of the service and feed operational lessons back into design. Weekly, 30 to 60 minutes, rotating chair, SRE attendance expected, developer partners invited.

Suggested running order:
1. Upcoming production changes.
2. Key metrics and capacity trends.
3. Outages worth a postmortem.
4. Pages: should each have paged, and in that way?
5. Non-paging events: what should have paged, what needs attention, what is noise to delete.
6. Previous and new actions, with owners.

Pre-fill the agenda in a shared document. In a video call between unequal groups, put the chair on the smaller side. If product developers cannot be invited, fix that relationship.

## With developer teams
- Learn the product and business goals; state what SRE will do for them.
- Plan jointly: shared goals with milestones, a kickoff, retrospectives, and a defined end state.
- Give a periodic state-of-production view; receive a state-of-product view.
- Settle friction by talking, ideally face to face, not through long review threads. Wait until tempers cool. Assume missing context. Praise good practice.
- Join designs before code exists.

## With customers and platform users
If others build on your platform, their reliability is partly yours and yours limits theirs.
1. Speak in SLIs and SLOs; without one, a customer invents an unstated target.
2. Audit what they measure; drop alerts that do not affect their objectives; share dashboards.
3. Measure for a month or two, then revisit targets against user satisfaction.
4. Review design and rank risks by error budget consumed.
5. Rehearse incidents and write joint postmortems.

This costs a lot per customer. Choose a sample deliberately (by revenue, feature use or workload type) and keep to the rule.

## Cross-site projects
- Work across sites only when there is a reason. Split into components that one site can own.
- Give components design documents and reviews; write decisions down.
- Time-box style debates and name an arbiter.
- Meet in person early. Avoid single-person projects for anything large.
- Prefer contributors with a concrete need who will maintain what they add; drive-by features rot.
- Keep a short team charter saying what is and is not supported.

## Making reliability work visible
Record and share gains, near misses and prevented outages; recognise people for prevention, not only rescue. Leaders should say what a priority change means. A declared priority code (yellow: business emergency within a quarter if unaddressed; red: within days or now) needs agreed criteria, leadership approval and exit criteria, or it stops being heard.

## Watch out for
- Metrics that look green while users suffer.
- Tone read into messages written under stress.
- Decisions made locally that leave the remote site out.
- During incidents, depending on chat or video that shares fate with the outage; test a backup channel. See [lessons-learned](lessons-learned.md).

## Related
[engagement-model](engagement-model.md), [incident-management](incident-management.md), [postmortems](postmortems.md), [error-budgets](error-budgets.md), [organizational-change](organizational-change.md), [outage-tracking](outage-tracking.md)

## Sources
- https://sre.google/sre-book/communication-and-collaboration/
- https://sre.google/sre-book/production-meeting/
- https://sre.google/workbook/engagement-model/
- https://sre.google/workbook/reaching-beyond/
- https://static.googleusercontent.com/media/sre.google/en//pdf/enterprise-roadmap-to-sre.pdf

_Created using Anthropic Claude._
