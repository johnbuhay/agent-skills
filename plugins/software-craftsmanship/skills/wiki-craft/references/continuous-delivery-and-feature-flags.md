# Continuous Delivery and Feature Flags
Keeping the codebase releasable at all times, and using flags to decide separately when code ships and when a feature goes live.

## Key ideas
- Continuous delivery, as described by Jez Humble and Dave Farley, is the discipline of keeping every commit on the mainline in a state that could be released to production at any moment, verified by an automated deployment pipeline that builds, tests and stages the change the same way every time.
- The deployment pipeline is the mechanism: a single path from commit to production-ready artifact, with each stage (unit tests, acceptance tests, performance tests, manual approval where needed) gating the next, so "it passed the pipeline" is a meaningful, repeatable claim.
- The central insight is separating deployment from release: deploying code to production infrastructure is an engineering event, and releasing a feature to users is a business event, and conflating them is what makes releases scary and rare.
- Feature flags (toggles) are the mechanism that performs this separation in the running system: code for an incomplete or risky feature ships to production dark, behind a flag that is off, and someone flips it on for some or all users independently of any deploy.
- Flags fall into distinct categories with different lifetimes: release flags (hide unfinished work, removed once the feature ships), experiment flags (drive A/B tests, removed once the experiment concludes), ops flags (kill switches and circuit breakers, often kept long-term), and permission flags (entitlements like paid tiers, often permanent by design).
- Flags that outlive their purpose are a form of technical debt with its own name, flag debt: every flag is a branch point that multiplies the number of code paths actually running in production, and an untracked pile of them makes the system harder to reason about than the branches they replaced.

## How to apply
1. Build or adopt a deployment pipeline that every change passes through, and treat a build that fails any stage as blocking, not advisory.
2. Default new risky or partial work to a release flag rather than a long-lived branch, so it can merge to trunk and deploy without being visible to users.
3. Tag each flag with its category and an expected removal date or trigger at creation time, not as an afterthought.
4. Schedule flag cleanup as real, visible work (a recurring ticket or a gate in the Definition of Done) rather than hoping someone remembers.
5. Keep a visible inventory of active flags and who owns each one, so "what state is production actually in" stays answerable.

## Watch out for
- A flag left in "temporarily" for a release often survives for years because removing it requires regression testing a path nobody wants to touch; the cost of removal only grows with time.
- Combinatorial explosion: a handful of independent flags can multiply into dozens of effective code paths, few of which anyone has actually tested together.
- Treating "we have CI/CD tooling" as equivalent to practicing continuous delivery; the tooling is necessary but the discipline of always-releasable trunk and small batches is what actually delivers the benefit.
- Ops and permission flags are legitimately long-lived; don't apply a blanket "all flags must die" policy that fights the category rather than the overstaying release flags.

## Related
[trunk-based-development-and-ci](trunk-based-development-and-ci.md), [dora-metrics-and-measuring-quality](dora-metrics-and-measuring-quality.md), [definition-of-done-and-quality-gates](definition-of-done-and-quality-gates.md)

## Sources
- Continuous Delivery, Jez Humble and Dave Farley (2010)
- Accelerate, Nicole Forsgren, Jez Humble, Gene Kim (2018)

_Created using Anthropic Claude._
