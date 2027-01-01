# Anti-Patterns and the Big Ball of Mud
The most common architecture found in real systems is no architecture at all — a haphazard accumulation of duct-taped fixes — and it usually gets there through a series of individually reasonable shortcuts, not through negligence.

## Key ideas
- A "Big Ball of Mud" is a system with no discernible architecture: code sprawls with tangled dependencies, duplicated logic, and inconsistent conventions, grown by accretion rather than by design. It is named as the de facto most common architecture in the industry, not a rare failure case.
- It happens to well-intentioned teams, not just careless ones: schedule pressure that rewards shipping over structuring, staff turnover that erases the tribal knowledge of why things were done a certain way, and the absence of anyone with the authority or time to enforce a boundary all push steadily toward mud even when every individual change seemed reasonable at the time.
- "Sweeping it under the rug" names the pattern of hiding a mess behind a thin, cleaner-looking interface rather than fixing it — the interface makes the mess bearable to work around but does nothing to stop it from growing underneath.
- "Throwaway code" becomes permanent when a prototype or quick fix, written with the explicit understanding it would be discarded, ships to production because it works and nobody carved out time for the version that was meant to replace it — a core driver of mud is that temporary code is far more durable than anyone plans for.
- Reversal is rarely a rewrite. A full rewrite freezes feature work, carries its own schedule risk, and tends to recreate the same pressures that produced the mud the first time.
- The strangler fig pattern: build the new, better-structured implementation alongside the old system, routing an increasing share of traffic or calls to the new path over time, until the old path has no callers left and can be deleted — the system is never down and never fully rewritten at once.

## How to apply
1. Accept that some mud is normal; the goal is to stop it from growing unchecked, not to achieve a mythical pristine state before shipping anything else.
2. Pick one bounded, high-value slice (a single feature area, a single aggregate, a single API) and refactor only that slice to a real standard, rather than attempting a system-wide cleanup that never finishes.
3. For a component that needs replacing, stand up the new version behind the same external interface and migrate callers incrementally (the strangler fig), verifying behavior at each step rather than cutting over all at once.
4. When you must take a shortcut under schedule pressure, name it explicitly (a tracked ticket, a code comment, an ADR) so it has a chance of being revisited instead of silently becoming permanent.
5. Protect any newly cleaned slice with a boundary (a module boundary, an interface, a lint rule, a code-owner review) so old habits don't seep back in once attention moves elsewhere.

## Watch out for
- Starting a full rewrite as the fix for mud — it usually takes longer than estimated, and the team ends up maintaining two systems during the transition.
- Treating "add an interface in front of the mess" as the fix by itself, with no follow-up plan to actually migrate what's behind it — this is the sweep-it-under-the-rug pattern repeating.
- Declaring victory on a cleanup after the first slice, then letting the rest of the system continue accreting mud at the same rate as before.

## Related
[clean-architecture](clean-architecture.md), [architecture-decision-records](architecture-decision-records.md), [domain-driven-design-strategic](domain-driven-design-strategic.md)

## Sources
- "Big Ball of Mud," Brian Foote and Joseph Yoder (1997, pattern paper, widely circulated in software engineering pattern literature)
- Working Effectively with Legacy Code, Michael Feathers (2004)

_Created using Anthropic Claude._
