# Error budget policy
The agreed, written answer to what changes, and who changes it, when the budget is nearly or fully spent.

## Key ideas
- Approval by product, development and operations is the test of whether the SLO is real. If any of them will not sign, revisit the SLI, SLO or resourcing.
- The policy protects users and also gives the development team permission to decline other work while reliability is restored.
- Lowering an SLO also lowers how often anyone responds; product must accept that knowingly.

## Contents
- Authors, reviewers, approvers, approval date, next review date, service summary.
- Triggers and the actions for each, with named owners.
- What is still allowed during a freeze (at minimum security fixes and the changes that repair the violation).
- How dependency-caused and externally-caused misses are treated.
- Which objectives are aspirational and carry no action.
- Escalation path when people dispute the calculation or the action.
- A short primer on budgets if readers need it.

## Worked example (workbook, four-week window)
Its stated aims are to protect users from repeated misses and to motivate balance. It is explicitly not a punishment: it gives permission to concentrate on reliability.

| Condition | Action |
|---|---|
| Within SLO | release as normal |
| Budget exceeded | halt all changes and releases except top-priority (P0) fixes and security fixes until back in SLO |
| One incident uses over 20% of the four-week budget | postmortem with at least one P0 action on the root cause |
| One class of outage uses over 20% over a quarter | P0 item in the next quarter's plan |
| Dispute on calculation or action | escalate to the CTO |

Reliability work is mandatory when the team's own bug or procedure caused the miss, when a postmortem shows a hard dependency could be softened, or when miscounted errors hid a real miss.

Feature work may continue when the cause was a company-wide network problem, another team's service (and that team has frozen to fix it), out-of-scope traffic such as load or penetration tests, or miscounted errors with no user impact.

The same appendix says changes account for roughly 70% of outages.

## Actions to choose from
1. Development puts reliability bugs from the last window at the top of the queue.
2. Development works only on reliability until back within SLO, with leadership backing to refuse feature requests.
3. Change freeze until budget recovers.
4. Intermediate steps before exhaustion: slower rollouts, earlier rollback.
5. Emergency, high-level approval: drop all external demands until exit criteria are met (back in SLO and recurrence made less likely: monitoring, tests, dependency removal, redesign).

## Dependency-caused misses
One view: our code did not cause it, so keep releasing. The other: freeze anyway to lower further risk. The workbook chapter judges the second better for users, applied with judgement, while its own example policy lets features continue if the owning team has frozen. Record the decision in advance.

## Sources disagree
The 2016 book describes releases halting or continuing on a quarterly budget. The 2017 article freezes all but urgent security and causal fixes until the window recovers. The 2018 workbook offers a range of responses on a rolling window, its example halting changes only once the budget is exceeded, and says to revisit the policy if stakeholders balk at enforcing it. Prefer the 2018 form, with its explicit triggers and exemptions; add earlier steps if the service needs them.

## Watch out for
- An exception agreed during a crisis means the policy was never agreed. Re-approve it.
- A freeze on a rolling window ends gradually; define the exit condition.
- Without authority to stop launches, enforcement is advisory.

## Related
[error-budgets](error-budgets.md), [slo](slo.md), [canarying](canarying.md), [postmortems](postmortems.md), [organizational-change](organizational-change.md)

## Sources
- https://sre.google/workbook/error-budget-policy/
- https://sre.google/workbook/implementing-slos/
- https://sre.google/sre-book/embracing-risk/
- https://static.googleusercontent.com/media/sre.google/en//pdf/calculus_of.pdf

_Created using Anthropic Claude._
