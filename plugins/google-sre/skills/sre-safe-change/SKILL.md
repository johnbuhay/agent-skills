---
name: sre-safe-change
description: Plan or review a production rollout or configuration change - risk classification, pre-merge checks, staged rollout and canary design, pass/fail criteria, rollback, and launch readiness review. Use when asked to plan, review or de-risk a deployment, config or flag change, infrastructure or platform upgrade, migration cutover or new service launch, to design or evaluate a canary, to decide go/no-go, or to write a rollback plan, even if the user only says "is this safe to ship?" or "how should we roll this out?".
---

# Safe change

Wiki pages named below belong to the `wiki-sre` skill (in its `references/` folder). If it is not installed,
follow this skill without them and say that the background was not read.

Produce a plan or review. Do not apply, sync, promote or roll back anything on a cluster or account without explicit approval in chat.

## 1. Gather
Read the repo and diff first; ask only for what is missing.
- What changes (binary, config, data, schema, infrastructure) and why now.
- Blast radius: services, clusters, regions, tenants that consume it.
- SLOs and remaining error budget; current traffic and peak times.
- How it is deployed, how it is undone, and how long each takes.
- Dependencies, deadlines, freeze windows, owner and approver.

## 2. Classify
Take the highest class that matches.

| Class | Typical signs | Minimum |
|---|---|---|
| Low | proven pattern, flag-guarded, quick revert, small traffic effect | tests, one canary stage, stated rollback |
| Standard | new behaviour or routine version bump | staged rollout with control comparison |
| High | shared platform, fleet-wide config, stateful data, access or network paths, irreversible step, big traffic change | all of the above, extra stages with long bake, rehearsed rollback, readiness review |

## 3. Check before rollout
- Version controlled and reviewed; build and config generation hermetic; artifacts pinned.
- Syntax, schema and meaning validated; unknown keys rejected; rendered diff read, not only the source diff.
- Tests pass on exactly what will ship. See testing (`testing-for-reliability` page).
- Old and new versions can run side by side (API, schema, cache formats).
- No path that locks operators out; if one exists, require an automatic revert or an independent access route.
- Details: the `configuration` page, release engineering (`release-engineering` page).

## 4. Design the canary
See the `canarying` page.
1. Pick the unit (pods, cluster, region, tenant, user cohort) and a control running the old version at the same time.
2. Set stages, widening by roughly tenfold. One canary at a time.
3. Pick a few SLI-based metrics, split by population, with windows no longer than the stage.
4. Write pass/fail thresholds and the absolute SLO guard before starting.
5. Check the sample: expected requests per stage must be enough to see the failure rate that matters. If not, lengthen or widen the stage, or add probes.
6. Cover peak load in at least one stage for performance risk; cover one full work unit for batch.

Exposure estimate: share of error budget spent = (traffic fraction x failure ratio x detection plus rollback time) / (SLO error ratio x SLO window). Assume failure ratio 1 unless there is evidence. Assumes even traffic.

## 5. Rollback
- Exact command or revert, who runs it, how long it takes, how success is confirmed.
- Name anything that cannot be rolled back (data writes, schema drops, one-way upgrades) and the forward fix or restore for it, with the restore tested.
- Prefer rollback to patching forward during user impact.

## 6. Decide at each stage

| Observation | Action |
|---|---|
| Thresholds met, sample sufficient | promote |
| Canary worse than control | halt, roll back, then investigate |
| Both degrade or SLO guard breached | halt; treat as incident until explained |
| No data, or analysis unavailable | do not promote |
| Failed, cause believed unrelated | show evidence before rerunning |

User impact: follow incident handling and record it in ops/incidents/YYYY-MM-DD-<topic>.md with cluster/namespace/region.

## 7. Readiness review (new services, launches, High class)
Walk the themes in the `launches` page: architecture, capacity and load test, failure modes, client retry behaviour, overload, operations and monitoring, security, external dependencies, rollout ownership. Skip what cannot apply and say so. Each gap gets an owner and blocks or does not block.

## Output
Keep it as long as the risk warrants. Save with the ticket under projects/, or notes/YYYY-MM-DD-<topic>.md; ask if unsure.

```
# Change: <title> (<cluster/region/namespace>, <date>)
Class: <low|standard|high> - <reason>
Summary and blast radius:
Pre-checks: <item - done | not done | not applicable>
| Stage | Population | Bake | Metrics and thresholds | Approver |
Budget exposure (assumptions):
Rollback: <steps, owner, duration, verification; irreversible parts>
Open risks: <risk - owner - blocks? >
Verdict: go | go with conditions | no-go
Not verified:
_Created using Anthropic Claude._
```

## Checks before delivering
- Every threshold has a number and a data source that was confirmed to exist.
- Rollback does not depend on the thing being changed.
- Unverified claims are listed; nothing is reported as tested that was not run.
- Remind the user to review it and share only with people allowed to see the source material.

## Sources and licence
Ideas drawn from Google SRE materials (CC BY-NC-ND 4.0), restated for private use; not endorsed by Google. Source URLs are on the linked wiki pages.

_Created using Anthropic Claude._
