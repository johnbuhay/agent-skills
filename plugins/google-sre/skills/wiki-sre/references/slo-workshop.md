# SLO workshop and adoption
A facilitated session where a mixed group derives SLIs and SLOs from user journeys, followed by the work of making them stick.

## Who and what
Developers, operators, their managers, product and business people; executive backing for consequences. Groups of 6-8 around one table, with a few roaming facilitators. Full day is recommended; 2.5 hours is possible.

| Block | Time |
|---|---|
| Intro | 15 min |
| SLIs, SLOs, budgets | 60 min |
| Developing SLOs and SLIs, with a simple worked journey | 60 min |
| Group exercise | 90 min |
| Example answer | 15 min |
| Questions | 60 min |

## Method per journey (ranked by business impact)
1. Choose SLI types from the menu in [sli](sli.md).
2. Turn each into an implementation: events, success rule, measurement point.
3. Walk the journey and find failures that would go unseen.
4. Set targets and window.

## Facilitating
- Train helpers first on the architecture and one full journey (about an hour).
- Ask questions rather than give answers; let people state assumptions.
- Steer groups off system redesign, and off spending more than half an hour on one journey's SLIs.
- A group that finishes early has not gone deep enough: ask what failure would slip past.
- Bring a blank worksheet per journey; give homework to draft SLOs for their own services.

Good practice journeys have a twist: third-party steps, asynchronous completion, very different request rates within one flow, client-only calls.

## Adoption beyond the room
- Start simple and imperfect; iterate with a monthly review and revise the set about every six months (Evernote; 99.95% monthly from one external status-page probe, with a second location confirming failures, maintenance counted as downtime).
- Share SLO dashboards with providers and dependency owners.
- Give the idea a common vocabulary, early adopters, training, automatic metric collection and leadership reporting (Home Depot's VALET: volume, availability, latency, errors, tickets; about 50 to 800 services in a year). For product owners it was simplifying the choice to a few availability tiers and stressing the cost of moving up.
- Annual goals for managers were part of their incentive.

## Watch out for
- Home Depot had not yet adopted error budget enforcement, and its alerts were not tied to the SLOs. Publishing numbers is only the first stage.
- Error budgets without executive backing settle no arguments.

## Related
[slo](slo.md), [error-budget-policy](error-budget-policy.md), [adoption-roadmap](adoption-roadmap.md), [training-and-onboarding](training-and-onboarding.md)

## Sources
- https://static.googleusercontent.com/media/sre.google/en//static/pdf/art-of-slos-howto-a4.pdf
- https://static.googleusercontent.com/media/sre.google/en//static/pdf/art-of-slos-slides.pdf
- https://static.googleusercontent.com/media/sre.google/en//static/pdf/art-of-slos-worksheet-a4.pdf
- https://sre.google/resources/practices-and-processes/art-of-slos/
- https://sre.google/workbook/slo-engineering-case-studies/

_Created using Anthropic Claude._
