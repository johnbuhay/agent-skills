# Operational overload
A team is overloaded when urgent work keeps displacing its priorities; left alone it does not correct itself.

## Key ideas
- Signs: low morale and complaints, long hours or working while ill, more sickness, a growing or unreviewed queue, slow ticket closure, high toil share, days of follow-up after each on-call shift.
- Perceived overload (the team feels swamped though volume barely changed) has the same effects as objective overload and can turn into it. Triggers include departures, unfamiliar services, noisy alerts, new deadlines, and a manager who does not listen.
- Vicious cycle: stress, mistakes, mistrust, less collaboration, more stress.
- Operations mode means answering growth with more people. The goal is that headcount tracks complexity, not load.

## How to apply
1. Quantify work now and over time (pages, tickets, follow-up hours), and ask each person to list everything they carry. Note recent stressors too.
2. Triage the whole list together: do, hand off, drop. When unsure, drop and mark for a second look; in one Google case almost nothing dropped was ever worth resuming, and two days cleared months of backlog.
3. Stop the noise: remove alerts that do not reflect user harm; silence known ones only for a bounded time, each with a tracking ticket, so outages are not hidden.
4. Protect time: confine operations to on-call, schedule interrupt-free project time, borrow on-call help from a sister team.
5. Reduce scope: hand a service back to its developers. Ask partner teams for help early.
6. Rebuild safety and control: listen without judging, decide transparently, train each other, give people areas of ownership, and give the team a manager with time for it.
7. Fix causes: prioritise project work that pays down toil even more than usual; align SLOs with dependencies; make services uniform.
8. Prevent relapse: agreed load metrics and a regular lightweight triage (one team triages every two weeks and acts when anyone holds more than 10 open tickets).

Recovery can take months; one team needed about a year.

## Embedding an SRE (2016 book)
Send one experienced SRE (two can provoke defensiveness) to improve habits, not to drain the queue.
- Learn: find the biggest stress sources, then latent risks: knowledge silos, undiagnosed recurring alerts, shallow postmortem actions, capacity plans that are just "add servers", services that draw complaints and have no SLI or SLO.
- Share: lead a blameless postmortem; sort the fires into work that should not exist and work that is part of the job.
- Change: write an SLO first, as the book considers it the most important lever. Let team members do the fixes and review them. Explain reasoning and ask questions that lead back to principles.
- Leave a written report with actions and keep reviewing for a few months.

## Organisational safety valve (2016 book)
When operations exceed the cap, send the excess back to the developers (tickets, bugs, on-call shifts) until load falls, or add people without adding scope. This needs management agreement in advance.

## Watch out for
- Sunk cost makes teams reluctant to drop half-done work.
- One metric imposed from above breeds distrust; choose measures with the team.
- The 2016 book focuses on process and headcount; the 2018 workbook (preferred) adds psychological safety and perceived load.

## Since publication (not from the sources)
Workload and health data about individuals is personal data; report at team level and follow local privacy rules.

## Related
[interrupts](interrupts.md), [toil](toil.md), [on-call](on-call.md), [slo](slo.md), [engagement-model](engagement-model.md), [postmortems](postmortems.md), [team-lifecycles](team-lifecycles.md)

## Sources
- https://sre.google/workbook/overload/
- https://sre.google/sre-book/operational-overload/
- https://sre.google/sre-book/introduction/

_Created using Anthropic Claude._
