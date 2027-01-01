---
name: sre-toil-and-load
description: Measure and reduce operational toil, decide what to automate, and recover a team from operational overload using SRE practice. Use when asked to quantify toil or ops load, analyse tickets, pages or interrupts, prioritise or justify automation, design ticket or interrupt duty, review a runbook for automation, plan a self-service replacement for requests, or when a team says it is drowning, firefighting, or has no time for project work, even if the word "toil" is never used. For pager load, rotation size and on-call health reviews use sre-incident-response.
---

# Toil and operational load

Wiki pages named below belong to the `wiki-sre` skill (in its `references/` folder). If it is not installed,
follow this skill without them and say that the background was not read.

Background: the `toil` page, the `automation` page, the `interrupts` page, the `operational-overload` page, the `simplicity` page. Read only what the task needs.

## Pick the mode
| Situation | Do |
|---|---|
| "How much toil do we have?" | Measure |
| One task or runbook, "should we automate it?" | Decide |
| Too many interrupts, no project time | Recover |

## Inputs to ask for
- Team size, rotation shape (primary, secondary, ticket duty) and period to analyse (default: last 90 days).
- Ticket and page sources (Jira queue or JQL, PagerDuty schedule or service), and any existing export.
- The team's own list of recurring duties, including ones that leave no ticket.
- Current limit on operational time and SLOs, if any.

Work at team level. Ticket and page data names people, and per-person workload or health data is personal information: it may need privacy approval (see any `*-work-*.md` file beside this one), so say so once and aggregate.

## Measure
1. Pull items read-only. Group by class of work, not by ticket (for example "namespace access request").
2. For each class record: count per month, hands-on minutes, interrupting or batchable, number of people able to do it. Add a context-switch cost to interrupting items and state the figure used. Mark estimates as estimates.
3. Test each class against: manual, repeated, automatable or removable, reactive, no lasting value, grows with the service. Overhead and lasting engineering are excluded.
4. Hours per month = count x (hands-on + switch cost) / 60. Report operational share of capacity and compare with the team's limit (else roughly one third; 50% as a ceiling).
5. Confirm the top classes with the people doing them before recommending.

## Decide
Take the first row that applies:
| Question | Action |
|---|---|
| Would not doing it harm users or the SLO? If no | Stop doing it |
| Can the cause be fixed at source? | File the fix with the owning team |
| Can it be batched or moved off the pager without risk? | Batch or ticket it |
| Do requests vary widely? | Structured request form, human behind it |
| Is it a common, well-defined request? | Self-service (pull request, script, API) with ticket fallback |
| Frequent, stable, safe to check by machine? | Automate, in small composable steps |
| Otherwise | Document it, assign to a role, revisit on a date |

Payback in months = build hours / (monthly hours saved - monthly upkeep hours). Treat a negative or very long result as a warning, then note non-time benefits (error reduction, security, response time, morale) separately rather than inflating the hours.

Before proposing automation that changes anything, require: input validation; dry run by default; a cap on items per run; empty selection does nothing; idempotent steps; capacity and health precheck; stop and escalate when unsure; a named owner. Do not run changes against clusters or services without explicit approval.

## Recover
1. Check the signs on the overload page; look at perceived load and recent changes, not just volume.
2. Within days: list everything in flight, triage into do / hand off / drop (drop when unsure, and keep a revisit list). Bound any alert silence in time and attach a ticket to each.
3. Within weeks: separate interrupt duty from project time; one ticket role and, as a separate rotation, one person on a small (20-30 hour) interrupt reduction project from a ranked backlog; review interrupt classes weekly. Consider a request funnel that routes to self-service or documentation before a ticket is filed.
4. Within a quarter: ship the top source fixes; consider returning a service to its owners.
5. Set a tripwire with an action attached (for example open tickets per person, or operational share above the limit for a month) and a review date.
6. Escalate what the team cannot fix alone (staffing, scope, deadlines) to management with the numbers.

## Output
Save analyses under `ops/investigations/YYYY-MM-DD-toil-<team-or-service>/README.md` when working in this workspace.

```markdown
# Operational load: <team>, <period>
## Summary
<load versus limit, the top causes, what to do first; 3-5 lines>
## Measurements
| Class of work | Per month | Hours/month | Interrupts? | Basis (data or estimate) |
## Plan
| Action | Type (stop/fix/batch/self-service/automate) | Saves h/month | Cost | Payback | Owner | Due |
## Team health and risks
## Tripwire and review date
## Gaps and assumptions
```
Add "Created using Anthropic Claude" to drafts, to stay until a human has verified them.

## Checks
- Every number traces to data or is marked as an estimate.
- At least one "stop" or "fix at source" option was considered before automation.
- Each action has an owner and date; a metric will show whether it worked.
- No individual is ranked or singled out.

## Sources and licence
Ideas from Google SRE materials (https://sre.google/books/), CC BY-NC-ND 4.0, and a USENIX ;login: article on interrupt reduction, restated for private use; not endorsed by Google or USENIX. Procedure, formulas and template are this skill's own.

_Created using Anthropic Claude._
