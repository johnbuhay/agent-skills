# Postmortems

A blameless written account of an incident, its impact, causes and follow-up, used to change the system.

## Key ideas
- Goals: a durable record, understanding of all contributing causes, and actions that make recurrence less likely or less damaging. Without follow-through it might as well not exist.
- Blameless: assume people acted reasonably on what they knew. Ask why the system let it happen and why the information was wrong or missing. Human error is a symptom, never the end of the causal chain.
- Root causes are the latent hazards (usually several); the trigger is what turned them into an incident. Either can be worth acting on.

## When to write one
Agree criteria beforehand: user-visible degradation past a threshold, any data loss, manual intervention such as rollback or rerouting, slow resolution, a monitoring miss, or a stakeholder request.

## Contents
Owner (one, with collaborators), status, dates, summary, quantified impact, detection, mitigation and resolution, root causes and trigger, timeline (start, detect, escalate, mitigate, end), what went well, what went badly, where luck helped, action items, glossary and links. Internal readers outside the team must be able to follow it.

## Action items
- Types: investigate, mitigate this event, repair damage, detect, mitigate future, prevent. At minimum mitigate and prevent.
- Each starts with a verb, is narrow, has a testable finish line, an owner, a priority and a tracker entry.
- Priority by risk of unmitigated recurrence: P0 high, P1 medium, P2 low, P3 trivial. A user-visible incident needs at least one P0 or P1.
- Balance quick fixes with design change; act on whole classes (monitoring of user symptoms, not the one metric that would have caught this); fix as early in the lifecycle as possible; agree items with other teams before assigning them; check similar past incidents.
- Prefer changing systems to asking people to be careful.

## Process
1. Start the draft at once from the live incident document; publish within days (the workbook's good example took under a week, the bad one four months).
2. Review: data captured, impact complete, analysis deep enough, actions adequate, language blameless. No draft goes unreviewed.
3. Share as widely as is useful, without end-user identifying data.
4. Track closure; close obsolete items; report burndown to leads.

## Analysis depth
Look beyond the broken component to dependencies and communication, and beyond this event to the trend. Depth has diminishing returns; do not spend a month on a 20-minute blip.

Across many postmortems, tag trigger and cause so trends show. Google's 2010-2017 data: binary pushes triggered 37% of outages and configuration pushes 31%, then user behaviour 9%, pipelines 6%, and provider changes, performance decay and capacity about 5% each, hardware 2%. Leading root-cause categories were software (41%), development process (20%), complex system behaviour (17%), deployment planning (7%) and network (3%).

## Culture
Leaders model blameless language and redirect "who" questions to "what warning signs were there". Reward closing actions, not only writing. Reading clubs, postmortem of the month and role-play replays spread the lessons.

## Watch out for
- No numbers, vague actions, equal priorities, several "owners", dramatic language, narrow audience.
- People avoiding involvement: review high-visibility postmortems for blameful wording and show good examples.
- Repeat incidents: check closure time, whether features outrank fixes, and whether the right actions were captured.

## Related
[incident management](incident-management.md), [outage tracking](outage-tracking.md), [error budget policy](error-budget-policy.md), [lessons learned](lessons-learned.md)

## Sources
- https://sre.google/sre-book/postmortem-culture/
- https://sre.google/sre-book/example-postmortem/
- https://sre.google/workbook/postmortem-culture/
- https://sre.google/workbook/postmortem-analysis/
- https://static.googleusercontent.com/media/sre.google/en//pdf/login_spring17_09_lunney.pdf
- https://static.googleusercontent.com/media/sre.google/en//pdf/Anatomy_Of_An_Incident.pdf

_Created using Anthropic Claude._
