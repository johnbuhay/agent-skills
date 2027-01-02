# Team lifecycles

How an SRE function grows from no SREs to many teams, and how teams are split, staffed and kept healthy.

## Three principles, adopted in order
1. Reliability targets (SLOs) with consequences. Possible with no SREs at all.
2. SREs get protected time for engineering that reduces future load.
3. SRE teams can regulate their own workload.

## First SRE
- Look for operations, software, monitoring, automation and architecture skills; SRE experience is not required.
- Place them in a product team, an operations team, or a horizontal role, based on your influence and the next year's problems. Experiment briefly, then stay stable.
- First work: SLOs if missing, monitoring gaps, postmortem actions, one source of toil.
- Warning signs: indistinguishable from other engineers, doing an unfair share of operations or the only one changing service configuration, SLOs ignored.
- Connect isolated SREs in a community.

## First team
Start as part of a major project, as a horizontal consulting team, or by converting an existing team. Renaming operations without changing practice can discredit the whole idea of SRE.

| Stage | Aim | Main risks and counters |
|---|---|---|
| Forming | Mix of software, systems and operations skill; seed with internal transfers | Set up to avoid the storming risks below |
| Storming | Shared habits and partner trust | Too many services: start with one important one, early. Firefighting, perfectionism: agree onboarding criteria. Gatekeeper image: ship tools that help other teams. Converted teams fear job loss: address it openly, create slack, train, change how performance is judged |
| Norming | SLOs and budget policy used; sustainable compensated on-call; bounded toil; postmortem culture | Check each of these is true before moving on |
| Performing | Partner in design; own the workload | Running out of interesting work leads to attrition |

Self-regulation in practice: choose whether and when to onboard; in overload, lower an SLO or move operational work back to developers; hand a service back if its SLO cannot be met within the toil limit. Teams without a partner developer team can instead stop feature work while the SLO is missed, and lower the SLO if it cannot be met within the toil limit and management adds no capacity.

## Growing and splitting
- Seed new teams with strong existing SREs; keep new hires under a third of a team.
- Split by architecture, language or location; name an owner for everything neither charter covers.
- Keep old on-call duties for a while; split rotations three to six months after the teams.
- Prioritise by financial or reputational impact and the minimum set the product needs to work.
- Organise around technology to survive developer reorganisations.

## Two sites
- Offsets of six to eight hours avoid night pages; three sites caused coordination problems.
- Keep parity: pages, tickets, interesting projects, size and seniority. Do not create a night shift.
- Move someone to seed the new site, and budget visits.

## Many teams
Rotation programmes for developers and short exchanges between SRE teams; a common curriculum; horizontal tooling teams; free mobility between teams; a periodic cross-team health review (pager load, budget, project completion, bugs); a launch coordination team for services that do not merit full support.

## Keeping teams healthy
- Heroism means covering a systemic gap with personal effort. It hides the problem, sets false expectations and burns people out. Explain this, redirect the hero to permanent fixes, and let the error budget absorb the failure that makes the gap visible.
- High-performing teams rest on psychological safety, dependability, clear structure, meaning and impact.
- Pay and promote SREs on par with developers; compensate on-call with money or time.
- Watch transfers in and out as a health signal.

## Watch out for
- Organisation shape: the workbook leaves it open; the 2022 enterprise report prefers a separate SRE reporting line with executive access, warns it must not become a silo, and allows that SRE can work without one given strong senior support.

## Related
[engagement-model](engagement-model.md), [training-and-onboarding](training-and-onboarding.md), [adoption-roadmap](adoption-roadmap.md), [toil](toil.md), [operational-overload](operational-overload.md), [on-call](on-call.md), [sre-fundamentals](sre-fundamentals.md)

## Sources
- https://sre.google/workbook/team-lifecycles/
- https://sre.google/resources/practices-and-processes/no-heroes/
- https://sre.google/workbook/engagement-model/
- https://static.googleusercontent.com/media/sre.google/en//pdf/enterprise-roadmap-to-sre.pdf

_Created using Anthropic Claude._
