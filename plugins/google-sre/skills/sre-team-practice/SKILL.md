---
name: sre-team-practice
description: Plan how SRE works with teams - production readiness reviews and service engagement or hand-back, on-call training and onboarding plans, forming or splitting an SRE team, and SRE adoption or tooling-migration plans with maturity scoring. Use when the user asks to assess whether a service is ready for SRE support, write a PRR or engagement agreement, build an onboarding or on-call learning plan, run a Wheel of Misfortune, design a team charter, roll out a practice or tool across teams, or prepare a production meeting, even if they do not say "SRE".
---

# SRE team practice

Wiki pages named below belong to the `wiki-sre` skill (in its `references/` folder). If it is not installed,
follow this skill without them and say that the background was not read.

Produce a short, evidence-based plan about people and process. Read only the wiki pages the task needs.

## 1. Pick the task

| Request | Read | Output |
|---|---|---|
| Readiness review, engagement, hand-back | `engagement-model` | PRR report |
| Onboarding, on-call training, game day | `training-and-onboarding` | Training plan |
| New, split or unhealthy team | `team-lifecycles` | Charter |
| SRE adoption, maturity check | `adoption-roadmap` | Scorecard and roadmap |
| Rollout or migration across teams | `organizational-change` | Change plan |
| Production meeting, partner or customer contact | `communication` | Agenda or agreement |

For failure-mode review also read `lessons-learned`.

## 2. Gather inputs
Look in the repository and workspace first; ask only for what is missing.
- Service or team, owners, users, business importance.
- SLOs and error budget policy, or their absence.
- Recent incidents and open follow-ups (ops/incidents/).
- Page and ticket load, toil share, rotation size.
- Deadline, sponsor, and who decides.

Never invent numbers. Mark unknowns as "not measured" and make measuring them an action.

## 3. Work it

### Readiness review
1. Choose the support level: documentation, consultation, platform, PRR, early engagement, or ownership.
2. Check each area against evidence (file, dashboard, config or incident): architecture and dependencies; SLOs, monitoring and alerts; on-call, playbooks and escalation; capacity and overload behaviour; release, canary and rollback; postmortem follow-ups; recovery test date; backup communication.
3. Classify each gap: blocker (threatens the SLO or cannot be operated), required before handover, or later.
4. State the decision: accept, accept with conditions, not yet, or hand back. Give exit criteria.

### Training plan
1. Describe the learners and what they must do afterwards, as observable actions.
2. Order the checklist by the path of a request or job; name experts and docs per item.
3. Add practice: postmortem reading, role play, safe breakage, shadow, reverse shadow.
4. Set readiness criteria, access tiers, mentor, and review date.

### Charter or team change
State scope and non-scope, services, partners, toil cap, workload levers, on-call arrangement, and the conditions for handing work back.

### Adoption or change plan
1. Say which change lens applies and why.
2. Score the maturity areas with evidence; choose at most three gaps.
3. Plan small steps with an early visible win, migration cost, champions, sceptics to test with, and a sunset date.
4. Define the adoption measure first, then the outcome measure.

## 4. Output template

```
# <Task>: <service or team> (<cluster/namespace/region if relevant>)
Date / Author / Status: Draft
## Decision or recommendation
## Context and evidence
## Findings
| Area | Evidence | Gap | Severity | Owner |
## Plan
| Step | Owner | Done when | Target date |
## Agreements both sides make
## Measures and review date
## Risks and open questions
_Created using Anthropic Claude._
```

For training plans, replace Findings with a table of module, objective, practice and sign-off.

Save where the workspace expects it: ops/investigations/<name>/ for one-off assessments, projects/ for epic work, notes/ for drafts. Ask if nothing fits.

## 5. Check before delivering
- Every finding cites evidence or says "not verified".
- Every action has an owner (or "unassigned") and a testable finish.
- The plan names what SRE will not do and how the engagement ends.
- No renaming-only "adoption", no single SLO for unlike services, no reliance on one person.
- Read-only: make no cluster, repository or ticket changes without the user's approval.
- Personnel data (performance, individual readiness, names) stays minimal; note that it needs Privacy Legal approval, and that employment or talent decisions need Technology Intake review.
- Keep the "Created using Anthropic Claude" line on internal drafts until a person has verified the content; share only with people allowed to see the source material.

## Sources and licence
Ideas from Google SRE materials (Site Reliability Engineering, The Site Reliability Workbook, training, enterprise roadmap and maturity assessment reports; source URLs are on each wiki page), CC BY-NC-ND 4.0 for the books. Private use; restated in our own words; not endorsed by Google.

_Created using Anthropic Claude._
