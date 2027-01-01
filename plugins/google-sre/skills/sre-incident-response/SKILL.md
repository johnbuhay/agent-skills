---
name: sre-incident-response
description: Run and coordinate a live production incident, troubleshoot it, write a blameless postmortem, or review on-call health, using Google SRE practice. Use when something is broken or degraded now ("we're seeing 5xx", "who should be IC", "draft a status update"), when asked to debug a production problem, write or critique a postmortem or COE and its action items, or assess pager load, rotation size, handoffs or playbooks. For building a report from Slack channels and PagerDuty incidents, use the incident-report skill instead.
---

# sre-incident-response

Wiki pages named below belong to the `wiki-sre` skill (in its `references/` folder). If it is not installed,
follow this skill without them and say that the background was not read.

Pick the mode: **live incident**, **troubleshoot**, **postmortem**, **on-call review**. Read only the wiki page you need.

## Ground rules
- Mitigate before explaining. Keep evidence.
- Make no change to a cluster, service, pager or ticket, and post no message, without the user's approval. Offer exact commands or drafts.
- Put artifacts in `ops/incidents/YYYY-MM-DD-<topic>.md`, with cluster, namespace and region in the first lines. Never record credentials or personal data.
- Separate observed facts from inference. Timestamp snapshots and state the time zone.

## Live incident
Ask for: symptom and who is affected, start time, cluster/namespace/region, recent changes, who is involved.

1. Declare? Yes if a second team is needed, customers can see it, or an hour of focused work has not solved it. When unsure, declare.
2. Set roles (IC, operations, communications, scribe). If the user is alone they hold all of them; say what to delegate first.
3. Open the state document (template below) and keep its top current.
4. Choose a mitigation: see emergency response (`emergency-response` page). State its risk and how to undo it.
5. Draft updates: impact, scope, workaround, current action, next update time.
6. Hand off explicitly with acknowledgement. Suggest relief on long incidents.
7. Close against exit criteria; list temporary changes to revert; assign the postmortem.

Roles and escalation: incident management (`incident-management` page).

```markdown
# <title> (<cluster> / <namespace> / <region>)
Status: active | mitigated | resolved    Severity:    Last updated (TZ, who):
Summary:
Impact:
Command post:
IC:        Ops:        Comms:        Scribe:        Next IC:
Exit criteria:
- [ ]
Actions (owner, ticket, state):
Temporary changes to revert:
Timeline (newest first):
- HH:MM who: observation or action
```

## Troubleshoot
1. Restate expected versus actual and how to reproduce.
2. Establish onset from metrics; list changes around that time.
3. Keep a table: hypothesis, test, predicted, actual, verdict. Test likely and low-risk ones first, read-only before mutating.
4. Narrow by walking or bisecting the request path.
5. Report probable causes and what was ruled out.

Detail: the `troubleshooting` page.

## Postmortem
If the raw material is in Slack or PagerDuty, run the `incident-report` skill first and build on its output. If a `*-work-*.md` file is beside this one, read it for local tooling.

```markdown
# Postmortem: <title> (<cluster> / <namespace> / <region>)
Owner:        Status: draft | reviewed | final        Incident date (TZ):
## Summary
## Impact (numbers, duration, or a labelled estimate)
## Detection
## Root causes (contributing factors) and trigger
## Mitigation and resolution
## Timeline (start, detected, escalated, mitigated, ended)
## Went well / Went badly / Where we were lucky
## Action items
| Action (verb first) | Type | Priority | Owner | Ticket | Done when |
## Glossary and links
```

Checks before handing over:
- No person or team blamed; no dramatic wording.
- Every lesson has an action; each has owner, priority, finish line.
- Mitigate and prevent both covered; detect, repair, investigate considered.
- User-visible impact has at least one P0 or P1.
- Similar past incidents in `ops/incidents/` looked at.
- Other teams have agreed their items, or are marked as not yet agreed.

Detail: the `postmortems` page, outage tracking (`outage-tracking` page).

## On-call review
Ask for: rotation size and sites, shift length, pages and incidents per shift over 3 or more weeks, share actionable, open follow-ups, playbook coverage.

| Signal | Concern when |
|---|---|
| Incidents per 12-hour shift | more than 2 |
| Time on on-call | above about 25% |
| Rotation size, 24/7 | under 9 at one site, under 6 per site with two |
| Shift length | over 12 hours, with a page or more a day |
| Time on-call per person | less than once a quarter |
| Alerts per incident | well above 1 |
| Pages | not actionable, no playbook, no tracking ticket |

Report: current numbers, breaches, top page sources by ticket, three to five fixes with owners, and what data is missing. Detail: the `on-call` page.

## Sources and licence
Ideas from Google SRE materials (CC BY-NC-ND 4.0), restated for private use; not endorsed by Google. Source URLs are on each wiki page.

_Created using Anthropic Claude._
