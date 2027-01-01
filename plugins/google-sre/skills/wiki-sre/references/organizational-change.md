# Organizational change

Getting people to change how they work, using change models as lenses, incremental delivery and adoption treated as part of the product.

## Choose a lens
No single model fits every case, and Google SRE did not standardise on one.

| Model | Use it for |
|---|---|
| Kotter's eight steps (urgency, coalition, vision, enlist, remove barriers, short wins, keep going, institutionalise) | Engineering-led change with real pressure |
| Prosci ADKAR (awareness, desire, knowledge, ability, reinforcement) | Planned people-centred change, such as tool consolidation; pacing it is hard for stretched operational teams |
| Lewin (unfreeze, change, refreeze) | Coarse macro planning |
| McKinsey 7-S | Checking both business and people elements |
| Bridges, Kübler-Ross | Supporting people through their reactions; not process models |
| PDCA | Improving an existing process; does not address the human side |

## Grassroots technical change (Waze pattern)
1. Make the pain visible to leadership and win engineering time.
2. Form a small group with SRE, developers and management.
3. Buy breathing room first: shed load and patch before rebuilding.
4. Run old and new side by side with a switch; move low-volume, high-value flows first.
5. Show wins, automate migration, then deprecate the old system.
6. Expect the next bottleneck and repeat.

When developers resisted owning releases, what worked was showing them value (release status and metrics dashboards), then piloting with volunteers; once that proved out, leadership set a goal for all teams, backed by training and consulting. Peer pressure from dependent teams finished the job.

## Common tooling adoption
- Staffing mattered. A virtual team splitting its time between tool work and on-call, across time zones, struggled; small, mostly co-located, dedicated teams with production experience delivered.
- Bottom-up works when the new thing is clearly better; "build it and they will come" did not.
- Migration cost is always felt as high. Drive it close to zero and state the benefit to the team, the person and the company.
- Publish plans and dates and hit them; trust comes from watching delivery.
- Test against many use cases, starting with the most sceptical users. Line up champions, testers and a sponsor.
- Add product management and user-experience skills.
- Measure adoption first, then effects such as how fast a new service can be run well.

## Introducing SRE practice
- Offer concrete early steps (track pager load, start postmortems, survey toil, make on-call sustainable) instead of asking for faith.
- Upskill existing staff and give them ownership of automating their own toil; this eases fear of replacement. One operations group that saw heavy toil as job security was handled this way.
- Use people who have done SRE elsewhere as catalysts and teachers.
- Expect a J-shaped curve: early wins, then a dip before larger gains. Do not quit at six months with no visible payoff.

## Watch out for
- Manufactured urgency when real growth already supplies it.
- Waiting for the perfect design; small iterations show value and fail cheaply.
- Frequent reorganisations, which drain confidence.
- Irreversible moves. You can reorganise again; you cannot unfire people.
- Mandates alone. Combine them with a better option, or end support for alternatives.

## Related
[adoption-roadmap](adoption-roadmap.md), [communication](communication.md), [team-lifecycles](team-lifecycles.md), [release-engineering](release-engineering.md), [monitoring](monitoring.md), [training-and-onboarding](training-and-onboarding.md)

## Sources
- https://sre.google/workbook/organizational-change/
- https://sre.google/sre-book/communication-and-collaboration/
- https://static.googleusercontent.com/media/sre.google/en//pdf/TrainingSiteReliabilityEngineers.pdf
- https://static.googleusercontent.com/media/sre.google/en//pdf/enterprise-roadmap-to-sre.pdf
- https://sre.google/resources/practices-and-processes/community-driven-software-adoption/ (listing page only; the report was not downloaded)

_Created using Anthropic Claude._
