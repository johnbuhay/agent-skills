---
name: sre-slo
description: Define SLIs and SLOs for a service, write an SLO document and error budget policy, design multiwindow burn-rate alerts (with the arithmetic), review an existing SLO, or plan and run an SLO workshop. Use when the user asks what to measure, what availability or latency target to set, how much error budget is left or was spent by an incident, why SLO alerts are noisy or missed an outage, to write Prometheus burn-rate rules, or to facilitate an SLI/SLO session with a team, even if they only say "set up alerting for this service" or "how reliable should this be".
---

# SRE: SLIs, SLOs and error budgets

Wiki pages named below belong to the `wiki-sre` skill (in its `references/` folder). If it is not installed,
follow this skill without them and say that the background was not read.

Read only the background pages the step needs.

## Ask first (skip what the repo or user already answers)
- Service, users, and the 1-3 journeys that matter most; who owns the product decision.
- Existing telemetry (gateway/mesh, app metrics, logs, probes, client) and at least 4 weeks of history.
- Traffic volume including the quietest hours; critical dependencies and their targets.
- Who is on call, current page load, and what happens today when things are bad.

## Pick the task
| Request | Do | Read |
|---|---|---|
| What should we measure | steps 1-2 | sli, product-focused-reliability |
| What target | step 3 | slo, risk-and-availability |
| What happens when we miss | step 4 | error-budget-policy, error-budgets |
| Alerts | step 5 | alerting-on-slos, monitoring |
| Is our SLO right | step 6 | slo |
| Workshop | follow the page, use the worksheet block below | slo-workshop |

## Procedure
1. Journeys: list each as user goal and steps; rank by business impact.
2. SLIs: good/valid for each, 3-5 per journey. Record validity, success rule (incl. 4xx/429), measurement point and blind spots. Prefer what is measurable today.
3. Targets: start from what users need; use current performance (read-only query, rounded down) only as a first guess to revisit. Never 100%. Keep SLOs few, and any SLA looser than the SLO. Default 28-day rolling window; two latency thresholds. Check the budget against dependencies and realistic recovery time (frequency x duration x scope). Mark every unvalidated number as a guess.
4. Policy: triggers, actions, owners, freeze exemptions, dependency-caused misses, escalation. Product, development and operations must all sign. Starting defaults (workbook example, four-week window), to be agreed rather than assumed:
   - budget exceeded: halt changes except P0 and security fixes until back in SLO
   - one incident over 20% of budget: postmortem with at least one P0 action
   - one outage class over 20% in a quarter: P0 item in next quarter's plan
   - dispute: escalate to a named executive (the example uses the CTO)
5. Alerts: burn rate = error ratio / (1 - SLO); budget spent at firing = burn x long window / SLO window; exhaustion = SLO window / burn.

| Severity | Long | Short | Burn (30d) | Spent | 99.9% threshold |
|---|---|---|---|---|---|
| page | 1h | 5m | 14.4 | 2% | 1.44% |
| page | 6h | 30m | 6 | 5% | 0.6% |
| ticket | 1d | 2h | 3 | 10% | 0.3% |
| ticket | 3d | 6h | 1 | 10% | 0.1% |

Both windows must exceed the threshold. Short = long/12. For a 28-day window either keep these rates (spend 2.1/5.4/10.7%) or use 13.44/5.6/2.8/0.93; say which. Page rule shape (adapt metric names):

```promql
(job:slo_errors:ratio_rate1h{job="svc"} > 14.4 * 0.001 and job:slo_errors:ratio_rate5m{job="svc"} > 14.4 * 0.001)
or
(job:slo_errors:ratio_rate6h{job="svc"} > 6 * 0.001 and job:slo_errors:ratio_rate30m{job="svc"} > 6 * 0.001)
```

Then check: can the burn threshold be reached (needs burn < 1/(1-SLO))? At the quietest hour, does one failure page (under about 70 requests/hour at 99.9%)? Detection for a total outage = long x burn threshold x (1-SLO), about 52 s for the 14.4 rule at 99.9%. Ticket alerts suppressed while a page fires. No `for:` as the severity control.
6. Review: compare budget loss with tickets and incidents; use the decision tables in the slo page.

## Output template
```markdown
# SLO: <service> (<cluster/namespace/region>)
Status, authors, reviewers, approvers, approved, next review
## Service and users
## Objectives
| Journey | SLI (good / valid) | Measured at | Target | Window | Budget (events) |
## Rationale (data period; which numbers are guesses)
## Blind spots and exclusions
## Error budget policy
Triggers and actions / owners / freeze exemptions / dependencies / escalation
## Alerts
| Severity | Windows | Burn | Threshold | Detection at total outage | Runbook |
```
Workshop worksheet, one per journey and SLI: journey; SLI type; specification (proportion of which events are good); implementations with pros and cons; target and window.

## Workspace rules
- Analyses and drafts go in ops/investigations/YYYY-MM-DD-slo-<service>/; rules and manifests belong in the owning repo (work in worktrees/), or ops/manifests/ until one exists.
- Queries are read-only. Do not apply rules, change alert routing or touch clusters without explicit approval.

## Checks before handing over
- Every SLI has a numerator, denominator and measurement point, and someone can query it.
- Arithmetic shown: budget in events, thresholds, detection time.
- A simulated or past incident would have fired the alert; a normal day would not. Test rules with promtool.
- Owner and policy approvers named, or listed as open.

## Sources and licence
Ideas from Google SRE materials (SRE book, SRE Workbook, Art of SLOs, ACM Queue), restated in own words; the books are CC BY-NC-ND 4.0. Private study use, not endorsed by Google. Sources are listed on each wiki page.

_Created using Anthropic Claude._
