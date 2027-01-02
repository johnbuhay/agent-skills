# Engagement model

How an SRE team decides which services to support, how it gets into them, what both sides owe each other, and how it leaves.

## Key ideas
- SRE time is scarce on purpose. Support goes where reliability matters to the business, not simply to whatever is least reliable.
- Engagement is wider than the pager: architecture and dependencies, monitoring, emergency response, capacity, change management, and performance.
- Earlier is cheaper. Design-stage input avoids redesigns that are very costly after launch.
- Engagement is not permanent. It should end, or change scope, when SRE engineering work stops adding value.

## Forms of support, lightest first

| Form | What SRE does | Fits |
|---|---|---|
| Documentation | Publishes production guidance for common technology | Most services |
| Consultation | A few hours of design or launch review | New features, modest risk; too shallow for large critical systems |
| Platform and frameworks | Builds paved-road components; developers keep on-call for application bugs | Many services; the way to scale past headcount |
| Production readiness review (PRR) | Assesses a running service, fixes gaps, then takes it on | Important launched services |
| Early engagement | Joins at design and stays through launch | Significant new systems or rewrites |
| Full or embedded ownership | SRE shares or holds production responsibility | The highest-value services |

The 2016 book describes simple PRR, early engagement and platform models. The 2018 workbook widens this to the whole service life cycle and adds how to end. The 2022 enterprise report advises publishing an explicit menu (embedded, consulting, infrastructure) so that requests do not turn into one-off arrangements.

## PRR phases
1. **Engage:** one to three reviewers agree goals, SLOs, likely design changes and the training plan.
2. **Analyse:** check against a service-specific checklist; read recent incidents and their follow-ups.
3. **Improve:** rank findings by reliability impact and negotiate a plan with developers, who do a real share.
4. **Train:** reviewers teach the whole receiving team with design walk-throughs and hands-on exercises.
5. **Onboard:** transfer operations, change control and access in steps, with developers available to back up and advise for a while.
6. **Improve continuously.**

Per-service PRRs took two or three SREs for two or three quarters. Framework-based services needed about one SRE for one quarter.

## Across the life cycle
- Design: best practices, pitfalls, prototypes, co-design.
- Development: capacity, redundancy, overload handling, load balancing, monitoring.
- Limited availability: set SLOs before general availability; share operations with developers.
- General availability: SRE does most operations; developers keep a slice, for example one seat in the rotation.
- Deprecation: SRE runs the old system and staffs for supporting two.
- Abandoned or shut down: developers take support back; references are removed.

## Ground rules to agree
- A hard cap on operational work.
- A measured SLO and an error budget that sets release pace and spare capacity. See [error-budget-policy](error-budget-policy.md).
- Developers stay involved in daily operations.
- Shared goals: SRE supports fast, safe releases; developers reserve time to fix what breaks reliability.
- Yearly roadmap, regular leadership contact, a periodic state-of-production report, and at least an annual face-to-face review.

When cooperation slips, match the response to the urgency: named engineers reprioritise, a reliability hackathon, a feature freeze, or all hands. With healthy budget left, favour velocity over disproportionate hardening.

One SRE team stretches furthest across services that belong to one product, share a tech stack and come from one or few developer teams.

## Ending an engagement
Signals: the service is optimised and stable, it matters less, it is being retired, work is mostly operations, roadmaps are absent, or effort exceeds value. Handing back can be temporary, to stabilise. Transfer the knowledge deliberately. A platform that lets developers run their own production safely is the good ending.

## Watch out for
- Taking a service without an SLO; the conversation has to happen later anyway.
- SRE becoming a gate that reviews every change.
- Operating a system while developers put all attention on its replacement, with the two teams no longer talking.
- SRE to developer ratios: under 10% in the workbook's engagement chapter; about 1:5 to 1:50 (often 1:10) in its lifecycle chapter. Treat neither as a target.

## Related
[team-lifecycles](team-lifecycles.md), [communication](communication.md), [slo](slo.md), [toil](toil.md), [launches](launches.md), [non-abstract-design](non-abstract-design.md), [operational-overload](operational-overload.md)

## Sources
- https://sre.google/sre-book/evolving-sre-engagement-model/
- https://sre.google/workbook/engagement-model/
- https://sre.google/workbook/reaching-beyond/
- https://static.googleusercontent.com/media/sre.google/en//pdf/enterprise-roadmap-to-sre.pdf

_Created using Anthropic Claude._
