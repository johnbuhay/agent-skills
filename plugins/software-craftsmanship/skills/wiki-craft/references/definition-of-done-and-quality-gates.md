# Definition of Done and Quality Gates
An explicit, team-agreed bar for what "finished" means removes the single most common source of quiet disagreement on a team: everyone's private definition of done.

## Key ideas
- Without a written Definition of Done, "done" silently varies person to person — one engineer means "code compiles," another means "tests pass," another means "deployed and verified in production," and nobody notices the gap until a ticket reopens or an incident traces back to a step someone assumed was covered.
- A Definition of Done is a checklist the whole team commits to for every piece of work, typically spanning categories like automated tests written and passing, code reviewed, documentation updated, security scanning clean, observability hooks (logs, metrics, traces) in place, and, where relevant, accessibility checked.
- Definition of Ready is the mirror image, applied before work starts rather than before it's called finished: are the acceptance criteria clear, are dependencies identified, is the work actually sized and understood enough to begin — catching an underspecified ticket before it wastes a sprint instead of after.
- A Definition of Done only has teeth if it's actually enforced at the point work is marked complete — as a checklist on the ticket, a required status on the pull request, or an automated gate in the pipeline — rather than living only as a document nobody consults.
- The categories in a Definition of Done should map to real past pain: a team that keeps shipping undocumented changes should put documentation in the list; a team that keeps shipping unobservable changes should put dashboards or alerts in the list. A generic checklist copied from another team misses the problems this team actually has.
- Quality gates (a CI check that blocks merge, a required review, a security scan that must pass) are the automatable subset of a Definition of Done; the parts that need judgment (is this documented well enough, is this the right level of test coverage) still need a human to actually look.

## How to apply
1. Write the Definition of Done with the team, not for it, pulling items from retrospectives on things that have actually gone wrong before.
2. Automate every item that can be automated (test run, lint, security scan, coverage threshold) as a blocking CI check, so the human-judgment items are the only ones left to discuss in review.
3. Keep the Definition of Ready short and focused on "can we start this without getting blocked halfway through," not a duplicate of the Definition of Done.
4. Revisit the list periodically — after an incident, after a retro that surfaces a new gap — rather than treating it as fixed at creation.
5. Make "done" status visible and tied to the checklist (a board column, a PR template, a merge gate) rather than a verbal claim in standup.

## Watch out for
- A Definition of Done that exists only as a wiki page nobody references at the moment of marking a ticket complete is aspirational, not operational, and provides none of the actual benefit.
- An overlong checklist that tries to cover every possible risk category slows every ticket down equally, including the trivial ones; scale the gate to the risk of the change where possible.
- Confusing Definition of Ready (can we start) with Definition of Done (can we call it finished) and using one checklist for both blurs the actual purpose of each.
- A Definition of Done written by one role (engineering) without input from the roles who feel its gaps (support, security, SRE) tends to miss exactly the categories that matter to them.

## Related
[estimation-and-agile-practices](estimation-and-agile-practices.md), [code-review-practice](code-review-practice.md), [continuous-delivery-and-feature-flags](continuous-delivery-and-feature-flags.md)

## Sources
- Extreme Programming Explained, Kent Beck (1999, 2nd ed. 2004) — the acceptance-criteria lineage behind Definition of Ready
- Scrum Guide, Ken Schwaber and Jeff Sutherland — Definition of Done as a named Scrum artifact

_Created using Anthropic Claude._
