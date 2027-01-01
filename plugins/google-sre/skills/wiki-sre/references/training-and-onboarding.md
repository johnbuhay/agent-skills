# Training and onboarding

Bring SREs to safe on-call with a deliberate, hands-on curriculum, then keep everyone current.

## Key ideas
- "Sink or swim" and ticket-queue apprenticeships are slow, stressful and exclude capable people.
- The main outcome is justified confidence plus reasoning skill, not volume of facts.
- People learn by doing. Teach only what the next exercise needs.
- Treat the programme like a service: measure it, test changes, remove its toil.

## Size the approach

| Situation | Approach |
|---|---|
| One small team, slow growth | Curated self-study with a named mentor, shadowing, talks, reading group |
| Small organisation, fast growth | A repeatable orientation on principles and your production stack |
| Large organisation, slow growth | In-person classes from volunteers, continuing education for existing teams |
| Large organisation, fast growth | Full programme: cohort orientation, team training, on-call classes, continuing education |

Low SRE experience needs principles and culture. Experienced hires need local differences. Long-tenured SREs need depth and news of infrastructure changes. In organisations new to SRE, expect resistance from long-tenured staff; pair upskilling with what is in it for them. See [organizational-change](organizational-change.md).

## On-call path for a new team member
1. **Learning checklist**, ordered (for example, follow a request from the edge to the backends). Each item lists experts, docs, facts to know and comprehension questions. A mentor checks answers.
2. **Starter project**: a small feature through release, a monitoring gap, or a small automation.
3. **Reverse-engineer the service** and teach it back; this exposes drift in everyone's model.
4. **Read curated postmortems** and hold reading sessions.
5. **Role-play incidents** (Wheel of Misfortune), from real or plausible failures.
6. **Break and fix a real but safe stack** under synthetic load.
7. **Shadow**, receiving copies of pages, then **reverse shadow**: the learner leads while a veteran watches and does not change state.
8. **Grant access in tiers** as checklist sections are completed.

At Google, time to on-call ranges from about three months to a year, by team. Have the newcomer refresh the stalest checklist sections; an expert reviews.

## Skills to cover
- Triage (impact and scope), then mitigate (fast, reversible), then resolve (remove the cause and its class).
- Incident roles, explicit delegation, handoff and escalation. See [incident-management](incident-management.md).
- Stress: recognise overload in yourself and others, and hand over before freezing.
- Hypothesis-driven debugging. See [troubleshooting](troubleshooting.md).
- Blameless review, toil reduction, large-system design. See [non-abstract-design](non-abstract-design.md).
- Where needed, software basics: version control, testing, design documents.

## Designing a course
- Follow analyse, design, develop, implement, evaluate (ADDIE).
- Write objectives as observable actions, with tool and standard, for example draining a cluster with a named tool inside a set time. Avoid verbs such as understand or know, which cannot be observed.
- Write a design doc: audience, outline, trainers, risks, success measures, launch and communication plan.
- Scaffold exercises: demonstrate, then coach, then advise from the side, then answer only when asked.
- Work in groups of about three with mixed experience; give each fault at least three clues.
- Pilot more than once before launch; train the facilitators.
- Keep principles separate from tool modules so tools can be swapped.

## Run the programme
- Measure coverage, confidence before and after, and follow-ups at 30 days and six months, including managers' views.
- Prefer a behavioural scale (no idea, with help, with docs, from memory, could teach) over numeric agreement scales.
- Give each item an owner and an expiry date; remove stale material.
- Use volunteer instructors and recognise the work in role descriptions and promotion.

## Watch out for
- Teaching only from runbooks; engineers must cope when procedures run out.
- Too much content. Instructors tend to add it.
- Recorded video that nobody can update.
- Completion falls for classes scheduled months after hire; schedule early where you can.

## Related
[on-call](on-call.md), [emergency-response](emergency-response.md), [postmortems](postmortems.md), [team-lifecycles](team-lifecycles.md), [interrupts](interrupts.md), [testing-for-reliability](testing-for-reliability.md)

## Sources
- https://static.googleusercontent.com/media/sre.google/en//pdf/TrainingSiteReliabilityEngineers.pdf
- https://sre.google/sre-book/accelerating-sre-on-call/
- https://sre.google/resources/practices-and-processes/training-site-reliability-engineers/

_Created using Anthropic Claude._
