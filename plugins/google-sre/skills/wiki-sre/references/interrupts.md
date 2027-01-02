# Interrupts
Unplanned or time-sensitive operational work, managed by how the team is organised rather than by individual willpower.

## Key ideas
- Operational load has three forms: pages (respond in minutes), tickets (hours to weeks), and ongoing duties such as rollouts and ad hoc questions (no formal deadline, still disruptive).
- Focus is expensive to rebuild. A 20-minute interruption is two context switches and can cost a couple of hours of real work.
- A person trying to do projects while interruptible does both badly. For someone assigned to interrupts full time they become the job, with clear goals and boundaries, which is less stressful.
- Polarise time: each day a person knows whether they are on projects or on interrupts, ideally in week-long blocks.
- The usual planning inputs (response target, backlog, severity, frequency, staffing) optimise response speed and ignore human cost.

## How to apply
**On-call.** The primary does only on-call work; write off the week for projects. If quiet, pick up tickets or cleanup that can be dropped at once. A project that cannot slip means someone else takes the shift. A secondary who only catches missed pages can do project work; one expected to share load cannot.

**Tickets.** Make ticket duty a defined role for a bounded period. Do not scatter tickets at random across the team. If one person cannot keep up, assign two. Others should not help informally, which hides the true load.

**Ongoing duties.** Give them to a role (for example release manager for the week) with a real handover, not to a person for the life of the change.

**Reducing volume.**
- Hand over tickets as you hand over pages, and review both regularly by class.
- When a root cause can be fixed soon, silence that class until the fix date, which also creates a deadline.
- Use policy as well as code: require complete requests, have requesters prepare the change for your review, deprecate or hand back a component whose root causes never get attention.
- Match customer effort to what they ask for, and in return answer promptly and usefully.

## Interrupt reduction as its own role
A Bigtable SRE team (USENIX ;login:, late 2016) found that round-robin tickets, routing to the expert, and giving them to the newest person all failed. So did asking two secondaries to clear the queue and also prevent recurrence: load rarely splits into whole people, and improvements did not happen.
- Run two separate rotations: one person owns all tickets (clear accountability, no cherry-picking), another does a small interrupt reduction project, roughly 20 to 30 hours, too big to squeeze in and too small for quarterly planning.
- Feed a ranked backlog from annoyances ticket handlers log and from the tech lead. Let people pick from the top items; finish last week's leftover first.
- If tickets exceed one person, lend the project person for a day a week, or relax response targets for a while and tell customers why.
- Check the slack first: if allocated ticket time minus time actually spent is well under one person, cut tickets or large projects to make room.
- Protect the role by publishing and tracking its output, and keep substantial projects in normal planning, for impact and for careers.
- Good starters: tag tickets with cause and time to fix, templates for documentation, fix the ten most annoying small bugs.

Reported results: one person could usually cover tickets, about three small projects finished every four weeks, and a request funnel built in about two weeks (questions leading to self-service or documentation, otherwise a ticket with the needed details) cut new tickets from 30+ to 15+ a week.

## Watch out for
- A rotation that everyone endures and then forgets never fixes anything.
- Doing tickets to look busy while assigned elsewhere.
- A short ticket deadline can push follow-up into the days after on-call, removing rest and project time (a case in the 2018 workbook).
- On-call load: the 2016 book suggests at most two incidents per 8 to 12 hour shift, so each can be handled and written up.

## Related
[on-call](on-call.md), [operational-overload](operational-overload.md), [toil](toil.md), [alerting-on-slos](alerting-on-slos.md), [communication](communication.md)

## Sources
- https://sre.google/sre-book/dealing-with-interrupts/
- https://sre.google/workbook/overload/
- https://sre.google/sre-book/introduction/
- https://static.googleusercontent.com/media/sre.google/en//pdf/45764.pdf

_Created using Anthropic Claude._
