# Service level objectives (SLOs)
A target for an SLI over a time window, set at the level where a typical user stays content, and used to decide what to work on.

## Key ideas
- Barely meeting the SLO should still leave users satisfied; missing it should mean some are not.
- Never 100%: users cannot perceive it, dependencies and networks prevent it, and it forbids change.
- An SLO needs an owner with authority to trade features against reliability, usually the product owner.
- An SLO without an agreed consequence is only a report. See [error-budget-policy](error-budget-policy.md).
- SLO is the internal target; an SLA is a contract with consequences. Test: if nothing explicit happens on a miss, it is an SLO. Keep the advertised or contractual figure looser than the internal one, and involve business and legal in SLAs.
- SLOs close a control loop: measure, compare, decide what is needed, act.

## Ready-to-use conditions
Stakeholders agree the SLO fits the product; the operating team agrees it is achievable without heroics or burnout; the organisation commits to acting on the budget; a review process exists.

## How to apply
1. Set targets. With no other information, round current performance to a manageable number and iterate. Business need should override past performance once known, and an aspirational target is what Art of SLOs asks workshop groups to aim for.
2. State how each is measured and under what conditions it holds. Keep them few and simple; drop any that could never win a priority argument. Starting loose and tightening is easier than the reverse. Avoid absolutes such as always available or unlimited scale.
3. Use two thresholds for latency (for example 90% under 100 ms and 99% under 400 ms) so both the typical case and the tail are covered.
4. Choose the window. Four weeks rolling is the general default (whole weeks keep weekend count constant). Add weekly views for prioritising and quarterly reports for planning. Calendar windows suit business reviews but forget a bad last day.
5. Group request types into a few classes (critical, fast, slow, low, none) instead of tuning each endpoint. Split by customer tier where promises differ.
6. Write it down: authors, reviewers, approvers, approval and review dates, service summary, SLI implementations, targets, window, budget calculation, rationale (say plainly if a number is a guess) and known blind spots.
7. Review monthly at first, less often once stable.

## Improving an SLO
Compare budget loss with support tickets, manual outage reports and incidents (rank correlation helps).

| Finding | Action |
|---|---|
| Users hurt, budget barely moved | tighten, or measure closer to users / cover more traffic |
| Budget burned, nobody noticed | relax, or fix a noisy SLI |
| Target needed but not yet reachable | track it as aspirational, with no policy consequence |

| SLO | Toil | User satisfaction | Response |
|---|---|---|---|
| met | low | high | ship faster, or move effort elsewhere |
| met | any | low | tighten the SLO |
| met | high | high | cut false alerts; else loosen temporarily or offload toil and fix |
| missed | low | high | loosen |
| missed | low | low | make alerting more sensitive |
| missed | high | high | loosen |
| missed | high | low | offload toil, fix product, automate mitigation |

## Sources disagree
- Window and budget: the 2016 book uses quarterly targets; the workbook (2018) and Art of SLOs prefer 28 days rolling. Prefer the latter. A 2017 ACM Queue article suggests monthly, quarterly above 99.99%.
- Starting point: the 2016 book says not to pick targets from current performance, and to start from what users need and work back to indicators; the 2018 workbook accepts it as a start if you iterate. Prefer the workbook.

## Watch out for
- Consistently beating the SLO by a wide margin teaches users to depend on the higher level. The book describes Google taking its Chubby lock service down on purpose in quarters where real failures had not used the allowance.
- Objectives chosen but never reviewed drift from what users feel.

## Related
[sli](sli.md), [error-budgets](error-budgets.md), [risk-and-availability](risk-and-availability.md), [slo-workshop](slo-workshop.md)

## Sources
- https://sre.google/sre-book/service-level-objectives/
- https://sre.google/workbook/implementing-slos/
- https://sre.google/workbook/slo-document/
- https://sre.google/workbook/slo-engineering-case-studies/
- https://sre.google/sre-book/embracing-risk/
- https://static.googleusercontent.com/media/sre.google/en//static/pdf/art-of-slos-slides.pdf
- https://sre.google/workbook/alerting-on-slos/

_Created using Anthropic Claude._
