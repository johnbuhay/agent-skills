# Adoption roadmap

Adopting SRE in an existing organisation: evolve what is there, start where reliability matters, and check maturity as you go.

## Before starting
- Name the outcome. "Better reliability" is not one; non-reliability goals such as cost or speed need extra work.
- Build on ITIL, DevOps or Agile rather than replacing them head on. Move change boards toward strategic oversight of continuous delivery, and network operations centres toward automation.
- Do not blend incompatible models unchanged, such as a central problem manager and team-owned postmortems.
- If a service gains nothing from SLOs, or nothing can change when one is missed, SRE adds little there.
- Secure executive sponsorship and explicit funding; a hidden budget line fails quietly.

## Sequence
1. Pick a first service that matters but is not the most critical or the legacy monolith.
2. Define SLIs from data, then SLOs; keep SLOs tighter than any SLA.
3. Agree what happens when the budget is spent. See [error-budget-policy](error-budget-policy.md).
4. Run the improvement loop: incident response, blameless review, risk ranking, work the reliability backlog.
5. Turn repeated fixes into shared platform capabilities, run as an internal product.
6. Expand by pull: offer the service and let teams come (suggested by a retailer interviewed in the 2022 report).

Plan direction, not a three-year task list. Prefer small reachable steps. Rank effort by business need: extra nines cost roughly ten times each. A healthcare practitioner interviewed in the 2022 report recommends starting with incident response and reviews (say six months) before SLOs; the workbook puts SLOs first. Either way, start a feedback loop early.

## Assess maturity
Google's customer reliability checklist scores five levels, from unmanaged through managed, defined, measured to continuous improvement, in:
- SLOs, dashboards, user-journey measurement
- Demand forecasting, capacity modelling, provisioning, utilisation
- Release, design and launch review, operational automation
- On-call, alert quality, postmortems

A New York Times account in the workbook scores maturity with the product team's leads before an engagement and again after it. Our suggestion, not from the sources: write the evidence for each score, pick the two or three gaps that hurt users most, and do not chase level 5 everywhere.

## Signs it works
- Feature delivery actually slows when reliability requires it.
- Reliability work is funded before outages.
- Heroics are discouraged.
- Work feels calmer and more preventive.
- Teams move into SRE voluntarily, and others ask for help.
- Pay and promotion match development.

Expect three to five years for a product to reach strategic reliability maturity, with regressions.

## Watch out for
- Renaming operations teams.
- Hiring an outsider to impose SRE, or buying capability through offshore augmentation; grow existing staff and hire to augment.
- One SLO for every service; it destroys trust in budgets.
- Making a metric the target (MTTR, ticket counts).
- A periodic toil week (for example quarterly) in place of continuous reduction.
- Overriding the budget policy for each important feature. Some give leaders a small fixed number of overrides.
- SRE forced onto systems that do not suit it, such as vendor-run hardware.
- Practices decaying after success; re-invest every few years.

## Since publication (not from the sources)
The maturity checklist carries no date and names no modern tooling; map its questions to what you run (for example Prometheus, GitOps delivery) before scoring.

## Related
[organizational-change](organizational-change.md), [team-lifecycles](team-lifecycles.md), [engagement-model](engagement-model.md), [slo](slo.md), [sre-fundamentals](sre-fundamentals.md), [product-focused-reliability](product-focused-reliability.md), [simplicity](simplicity.md)

## Sources
- https://static.googleusercontent.com/media/sre.google/en//pdf/enterprise-roadmap-to-sre.pdf
- https://static.googleusercontent.com/media/sre.google/en//pdf/cloud-cre-production-maturity-assessment.pdf
- https://sre.google/workbook/team-lifecycles/
- https://sre.google/workbook/engagement-model/
- https://sre.google/workbook/error-budget-policy/
- https://sre.google/resources/practices-and-processes/enterprise-roadmap-to-sre/

_Created using Anthropic Claude._
