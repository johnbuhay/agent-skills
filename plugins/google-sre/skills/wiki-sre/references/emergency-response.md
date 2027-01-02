# Emergency response

What to do when things are badly broken: limit the harm first, get help, use paths you have already tested.

## Key ideas
- Stop or shrink user impact before explaining it. A generic mitigation (roll back, drain or move traffic, add capacity, disable a feature) works without knowing the cause; you only need to know roughly where it is.
- Preserve evidence while mitigating (logs, graphs, state).
- Feeling overwhelmed is a reason to bring in more people.
- Impact is roughly (time to detect + time to mitigate) x size of impact x how often it happens. Attack each term separately.
- Once a human has to act, expect the outage to last at least 20 to 30 minutes, so automation and self-healing matter.

## How to apply
1. Assess who is affected and how badly.
2. Ask what changed last (release, config, automation run, traffic).
3. Apply the least risky mitigation that fits:

| Situation | Mitigation |
|---|---|
| Began with a release or config push | Roll back (check data and API compatibility first) |
| One zone, region or cell is bad | Drain or shift traffic, having checked the rest can carry it |
| Overload | Add capacity, shed or throttle, drop expensive work |
| One feature is failing | Turn its flag off |
| Automation is doing damage | Stop or freeze the automation and other production changes |
| Data is being corrupted | Stop writes, even at the cost of availability |

4. Then find causes ([troubleshooting](troubleshooting.md)) and write the [postmortem](postmortems.md).

## Lessons from the worked examples
- **A test can cause the outage.** Be ready to abort, and test the rollback of the test itself before running it.
- **A config push can take down everything at once**, including the tools and channels you use to respond. Keep out-of-band communication and alternative access, and use them often enough to trust them. Canary all changes, including ones that look low-risk.
- **Automation acts at fleet speed.** Require sanity checks, treat an empty selection as "nothing" rather than "everything", rate-limit destructive steps and provide an emergency stop.
- **Recovery is its own load problem.** Mass reinstall or restart can overwhelm the systems that do it.
- **Alert storms hinder responders.** Group and silence duplicates.
- The person who made the change often holds the most context. Bring them in without blame.

## Prepare
- Build and practise mitigation tools before they are needed; mine past postmortems for the ones you wished you had.
- Design for partial failure: redundancy (N+2), graceful degradation, cached fallbacks for dependencies, progressive rollouts, no global changes in one step. See [cascading failures](cascading-failures.md) and [handling overload](handling-overload.md).
- Break things on purpose under control and ask "what if" questions about power, network, datacentre loss or a compromised server.

## Watch out for
- Chasing the root cause while users are still failing.
- A slow bespoke fix when a blunt one is available. In the workbook's cluster-creation outage, reverting images would have ended it about two hours sooner.
- Rolling forward with a quick fix that needs building and testing; rollback is usually faster.
- Untested rollback procedures.
- Automated quick fixes that hide the underlying fault.

## Since publication (not from the sources)
With GitOps delivery, roll back by reverting in Git (or pausing reconciliation first), otherwise the controller reapplies the bad state.

## Related
[incident management](incident-management.md), [on-call](on-call.md), [canarying](canarying.md), [release engineering](release-engineering.md), [testing for reliability](testing-for-reliability.md)

## Sources
- https://sre.google/sre-book/emergency-response/
- https://sre.google/workbook/incident-response/
- https://sre.google/workbook/on-call/
- https://sre.google/workbook/postmortem-culture/
- https://sre.google/sre-book/effective-troubleshooting/
- https://static.googleusercontent.com/media/sre.google/en//pdf/Anatomy_Of_An_Incident.pdf

_Created using Anthropic Claude._
