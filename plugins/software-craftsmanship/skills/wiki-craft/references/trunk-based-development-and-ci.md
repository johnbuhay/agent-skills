# Trunk-Based Development and Continuous Integration
Keeping everyone's changes merging into one shared line at least daily, in small pieces, so integration stays cheap instead of becoming a project of its own.

## Key ideas
- Trunk-based development means committing directly to the mainline, or through branches that live hours rather than weeks, so the gap between "I wrote this" and "this is integrated with everyone else's work" stays small.
- Continuous integration is the practice this enables, not a Jenkins job: the original idea is that every developer integrates into a shared mainline at least once a day, each integration verified by an automated build and test suite, so that divergence between any two developers' code is never more than a day old.
- A long-lived feature branch is a batch of unintegrated change sitting in inventory. The longer it lives, the more the mainline drifts underneath it, and the merge, when it finally happens, carries the accumulated risk of every day it was deferred.
- This is the same batch-size argument found across lean manufacturing and the software delivery research: smaller batches of change integrate and deploy more predictably, and the data correlates smaller batch sizes (and the trunk-based, small-branch workflows that produce them) with both higher throughput and better stability, not a trade-off between the two.
- A CI pipeline without trunk-based development just runs tests on branches that still diverge for weeks; it gets the automation without the actual benefit, which is small, frequent integration.
- Techniques that make trunk-based development practical: feature flags to hide incomplete work behind a toggle instead of a branch, branch-by-abstraction for larger structural changes, and a fast, reliable automated test suite that gives confidence to merge often.

## How to apply
1. Default new work to short-lived branches (ideally under a day) merged back to trunk via small, frequent pull requests, or commit straight to trunk with pre-commit checks if the team's maturity supports it.
2. Keep the main branch always green: a red build on trunk is the team's top priority to fix, not a background annoyance.
3. Use feature flags to merge incomplete work safely rather than keeping a branch open until the feature is "finished."
4. Invest in test suite speed and reliability first; trunk-based development without trustworthy fast tests just means merging broken code quickly instead of slowly.
5. For a genuinely large or risky change, prefer branch-by-abstraction (introduce the new path behind an interface, migrate incrementally, delete the old path) over a long branch that diverges from trunk.

## Watch out for
- "We do CI" often just means "we have a CI server," while branches still live for weeks; check the actual branch lifetime, not the tooling.
- Teams new to trunk-based development sometimes drop code review to go faster; keep review but make it fast and small (see code-review-practice), not absent.
- A codebase without adequate automated tests cannot adopt trunk-based development safely — fix the test gap first, or the team will be merging broken code with high confidence.
- Treating "no branches" as the goal in itself, rather than "small, frequent integration," can push people toward committing half-working code to trunk without the flags or discipline to hide it from users.

## Related
[continuous-delivery-and-feature-flags](continuous-delivery-and-feature-flags.md), [dora-metrics-and-measuring-quality](dora-metrics-and-measuring-quality.md), [code-review-practice](code-review-practice.md)

## Sources
- Continuous Integration, Martin Fowler (martinfowler.com) — the canonical description of integrating at least daily
- Accelerate, Nicole Forsgren, Jez Humble, Gene Kim (2018)
- The DORA State of DevOps reports (dora.dev) — batch size and branch lifetime correlated with delivery performance

_Created using Anthropic Claude._
