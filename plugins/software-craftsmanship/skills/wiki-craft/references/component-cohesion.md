# Component Cohesion
Three principles for deciding which classes belong in the same deployable component together — and why that decision is never really finished.

## Key ideas
- A "component" here means a unit of deployment and release — a package, library, or module boundary that gets versioned and shipped as a whole, not just a folder for tidiness. Cohesion principles answer "what goes together"; coupling principles (see [component-coupling](component-coupling.md)) answer "how do components depend on each other."
- The Common Closure Principle (CCP) says: group classes together that change for the same reasons, at the same times, and keep apart classes that change for different reasons. This is SRP applied at the component level — if a single business rule change forces edits across five separately-deployed components, you've under-grouped; if one component must be rebuilt and redeployed for unrelated reasons constantly, you've over-grouped. CCP optimizes for minimizing the number of components you have to touch and re-release per change.
- The Common Reuse Principle (CRP) says the opposite-feeling thing: don't group classes together that aren't reused together. If consumers of your component only ever need a subset of its classes, but depending on the component pulls in all of them, every consumer is forced to accept (and be exposed to the churn of) classes it never uses. CRP optimizes for minimizing what a consumer is coupled to.
- The Reuse/Release Equivalence Principle (REP) says the granule of reuse is the granule of release — if you want others to depend on and reuse a piece of your code, it needs its own release cycle, versioning, and change log; you can't meaningfully "reuse" a class that's bundled inside a component whose releases are driven by unrelated concerns.
- CCP and CRP pull in genuinely opposite directions, and that tension is the actual work of component design, not a sign one of them is wrong. CCP wants to merge things that change together, even if they're not always used together, to limit the number of components you redeploy per change. CRP wants to split things that aren't always used together, even if they sometimes change together, to limit what each consumer depends on. A codebase at the "CCP-heavy" extreme (everything related jammed into one component) is easy to change but imposes large unwanted dependencies on consumers; a codebase at the "CRP-heavy" extreme (every class its own component) is easy to reuse precisely but has a huge surface of tiny components to manage and release.
- In practice, where you sit on that tension changes as a project matures. Early on, when requirements and reuse patterns are still unknown, Martin Martin's own books describe teams erring toward fewer, larger, CCP-weighted components (optimizing for not having to touch N places per change, since reuse isn't established yet). As real consumers and genuine reuse patterns emerge, pressure builds to split out the subset that's actually reused independently, moving the boundary toward CRP.
- This is why component boundaries are described as "gardening" rather than "architecture decided on day one": the correct boundary is a function of how the component is actually being changed and consumed, which you only learn by watching it over time. Redrawing component boundaries is expected, ongoing maintenance, not a sign of an initial design mistake — treat a persistently awkward boundary as a signal to split or merge, not as a problem to route around with more coupling.

## How to apply
1. When deciding whether two classes belong in the same component, ask two separate questions: "do they change for the same reason" (CCP) and "are they always consumed together" (CRP) — they can have different answers, and that's useful information, not a contradiction to resolve immediately.
2. If a change routinely requires touching multiple components in lockstep, that's a CCP signal to merge those components, even if it means consumers take on a slightly larger dependency.
3. If consumers routinely depend on a component but use only a small, stable slice of it, that's a CRP signal to split that slice into its own component with its own release cadence.
4. Give any component meant for reuse outside its own team a real version number and changelog (REP) — a component with no independent release story isn't actually reusable no matter how clean its code is.
5. Revisit component boundaries on a cadence (e.g., each major release, or when onboarding a new consumer) rather than only when something breaks; treat it as routine gardening, not an emergency fix.

## Watch out for
- Drawing final component boundaries at project kickoff based on guessed-at reuse patterns — the correct boundary depends on real usage data you don't have yet; expect and budget for the boundary to move.
- Over-rotating to CRP too early by splitting into many tiny components before any real external consumer exists, which multiplies release and dependency-management overhead for reuse that isn't happening yet.
- Treating a stable boundary as permanently correct; a component that was rightly merged for CCP reasons two years ago may now have an independently-reused subset that CRP says should split out.
- Resolving CCP/CRP tension by adding more inter-component coupling (shared mutable state, back-channel calls) instead of actually redrawing the boundary — this masks the tension rather than resolving it, and usually shows up later as a dependency cycle (see [component-coupling](component-coupling.md)).

## Related
[component-coupling](component-coupling.md), [solid-principles](solid-principles.md), [technical-debt](technical-debt.md)

## Sources
- Agile Software Development: Principles, Patterns, and Practices, Robert C. Martin (2002)
- Clean Architecture, Robert C. Martin (2017)

_Created using Anthropic Claude._
