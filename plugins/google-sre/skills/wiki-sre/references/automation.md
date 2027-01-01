# Automation
Software that does operational work; best of all is a system designed so the work never arises.

## Key ideas
- Benefits go beyond time saved: consistency, faster repair and reaction, a single place to fix mistakes, a platform to extend, measurable processes, and anyone can run the task.
- It multiplies force in whatever direction it points, so careless automation causes large outages quickly.
- Maturity ladder (using database failover): by hand; a personal script; a shared generic script; automation shipped with the product; a system that detects and handles it itself. Aim for autonomous, not merely automated.
- Autonomy is hard to retrofit. Design for it: decoupled parts, APIs, few side effects, introspection.
- Owners of a service should own its automation. When a separate turnup team ran other teams' scripts, the scripts rotted and nobody was motivated to make services easy to automate.
- Like test code, automation decays unless it tracks the system. Rarely run paths (failover) are the most fragile.

## How to apply
- Ask first: can the task be dropped, or the system or workflow simplified?
- Do not transcribe the human steps literally. Build small composable pieces, each with one job.
- Start small and improve. Partial automation is fine: a structured request form with an engineer behind it, then self-service with a ticket fallback. Moving most requests to self-service is already a large win.
- Do not wait for perfect diagnosis. One team studied switch memory errors for nearly three years; a simple drain, reboot and reinstall policy, replacing hardware on repeat, would have served from the start.
- Consider existing third-party or open-source tools, especially for one-off migrations.
- Where you can, change or remove nonconforming items rather than coding every special case.
- Budget for failure of new automation, and test it with the newest and least expert users.

## Safety checklist for powerful automation
- Validate inputs, including those from upstream systems.
- Check capacity and redundancy before any removal; refuse one that would isolate capacity.
- Add timeouts, health checks and a second independent limit on blast radius (items touched per run), plus rate limiting.
- Make steps idempotent so a rerun is safe.
- Never read an empty selection as "everything". That bug wiped the disks of a whole fleet of edge caches.
- Do not infer safety from implicit signals (an unused disk is not an empty machine).
- When unsure, stop and hand to a human, with enough context to act.
- Watch read load and do not create new tickets for others.

## Measuring success
Latency, error rate, rework rate, human time saved across every group involved, and user feedback.

## Automation as software engineering
SRE-built tools do best treated as products: real users, a roadmap, a minimum viable version, documentation, support for early adopters, the same review and testing standards as any service, and protected uninterrupted time. Good candidates have builders who know the problem and can ship in increments; poor ones need all-or-nothing delivery or are either bespoke to one team or too generic to fit anyone. One useful technique from capacity planning is to capture intent (needs, redundancy, dependencies, priority) and let software derive the allocation, rather than hand-maintaining specific resource requests.

## Watch out for
- Operators lose the skill to act manually, and sometimes the manual path no longer exists. Practise, and keep the system observable.
- Automation can live for years. Plan who maintains it; policy separated from engine ages better.
- A test-then-fix loop with non-idempotent fixes can leave things worse than before.

## Since publication (not from the sources)
Reconciliation controllers (Kubernetes operators, GitOps) are now the common way to get idempotent, self-healing automation. LLM agents that act on production need the same safeguards as above, with tighter approval gates.

## Related
[toil](toil.md), [simplicity](simplicity.md), [release-engineering](release-engineering.md), [canarying](canarying.md), [configuration](configuration.md), [emergency-response](emergency-response.md)

## Sources
- https://sre.google/sre-book/automation-at-google/
- https://sre.google/workbook/eliminating-toil/
- https://sre.google/sre-book/software-engineering-in-sre/

_Created using Anthropic Claude._
