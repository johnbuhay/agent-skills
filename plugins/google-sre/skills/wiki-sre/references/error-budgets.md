# Error budgets
The unreliability an SLO permits (100% minus the target), treated as something to spend.

## Key ideas
- Budget = (1 - SLO) x valid events in the window. At 99.9% with 3,000,000 requests in four weeks, 3,000 may fail; an outage causing 1,500 failures costs half.
- Each objective has its own budget.
- It is in effect an objective for how often the other objectives may be missed. Track it daily or weekly, and report monthly or quarterly.
- It gives product and operations one shared number, replacing arguments about risk with a measurement.
- Spend it on releases, experiments, planned work and downtime, and inevitable failures.
- Infrastructure and dependency failures spend it too: users do not care whose fault it was.
- While budget remains, teams can move fast and police themselves; as it drains they have reason to slow down.

## How to apply
- Consumption = bad events so far / budget.
- Burn rate = observed error ratio / (1 - SLO). 1 spends exactly the budget over the window. See [alerting-on-slos](alerting-on-slos.md).
- Rank incidents by budget consumed to decide which deserve deep review; the workbook example policy draws the line at over 20% of the four-week budget (see [error-budget-policy](error-budget-policy.md)).
- Compare fixes by expected budget saved. Worked case from the workbook (97% SLO, 109,897-error budget): a bad release costing 14,066 errors is 13%; a 20-hour database restore costing about 72,000 is 65%. If bad releases happen 2-3 times a year and that server failure once in five years, release safety still wins by about two to one.
- Report it: a dashboard of remaining budget within the window, and trend reports against earlier quarters.

## Time-based reading
A budget can be read as downtime for intuition (99.9% over 28 days is about 40 minutes of total outage), but count events when you can: partial failures and uneven traffic make minutes misleading. See [risk-and-availability](risk-and-availability.md).

## Watch out for
- It approximates unhappiness. One long outage, several short ones and a steady trickle can cost the same budget and feel very different.
- With a calendar window, the final size is unknown until traffic has arrived.
- Low traffic makes single failures expensive.
- A budget with no agreed consequence changes nothing.
- A team that cannot ship may have an SLO that is too tight; loosening it is a legitimate, explicit product decision.

## Related
[slo](slo.md), [error-budget-policy](error-budget-policy.md), [alerting-on-slos](alerting-on-slos.md), [postmortems](postmortems.md)

## Sources
- https://sre.google/sre-book/service-level-objectives/
- https://sre.google/workbook/error-budget-policy/
- https://sre.google/sre-book/embracing-risk/
- https://sre.google/workbook/implementing-slos/
- https://static.googleusercontent.com/media/sre.google/en//static/pdf/art-of-slos-slides.pdf
- https://sre.google/workbook/slo-document/

_Created using Anthropic Claude._
