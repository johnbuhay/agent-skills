# Estimation and Agile Practices
Estimating software is structurally harder than estimating most other work, and the practices that help treat an estimate as a planning input rather than a promise.

## Key ideas
- Software estimation is hard because the work is intellectual and often genuinely novel: a well-understood task (building the twentieth CRUD screen) estimates reliably, but most interesting work involves at least one unknown unknown — a dependency, a data quirk, an API limitation — that nobody could have listed in advance because nobody knew to look for it.
- The cone of uncertainty describes how estimate accuracy narrows as a project proceeds: early in a project, even a careful estimate can be off by a wide multiple in either direction, and only as design and implementation resolve unknowns does the range tighten toward the actual outcome.
- Relative estimation (story points, t-shirt sizes, planning poker) sidesteps some of this by asking "is this bigger or smaller than that other thing we already built," a comparison people are better at than predicting absolute hours, and it stays useful for sequencing and capacity planning even when the underlying hour-estimate would have been wrong.
- Absolute time estimates (hours, days) are what stakeholders usually want to hear, but they invite the single error that causes the most damage: once a number is said out loud, it tends to calcify into a deadline regardless of how much uncertainty surrounded it when it was given.
- The planning game from Extreme Programming splits the decision cleanly: the business side decides what to build and in what order (scope and priority), and the engineering side decides how big each piece is and what risks it carries (effort and technical risk) — neither side should be making the other's call.
- Treating an estimate as a commitment inverts the incentives: people start padding estimates defensively, or they hit the number by cutting corners nobody asked them to cut, and the organization never learns why the original guess was wrong because admitting the gap looks like a broken promise instead of information.

## How to apply
1. Use relative sizing for day-to-day planning and reserve absolute dates for the few cases that truly need one, built from a measured velocity rather than summed point-by-point hour guesses.
2. Make the planning game's split explicit: let whoever owns the roadmap pick priority and scope, and let the people doing the work size it and flag risk, without either side overriding the other's half.
3. Re-estimate as unknowns resolve rather than anchoring to the number given at kickoff; a mid-project estimate update is information, not a failure.
4. When a stakeholder needs a date, give a range that reflects the cone of uncertainty at the current stage, and say explicitly what would have to be true for the low end versus the high end to land.
5. After the fact, compare estimate to actual without assigning blame, purely to calibrate the next estimate; a team that can't discuss a miss without it turning into a performance conversation will stop giving honest estimates.

## Watch out for
- Converting a story-point estimate back into committed hours for a deadline defeats the purpose of using relative points in the first place.
- "Just add a buffer" multiplying estimates by a fixed padding factor hides the real uncertainty instead of communicating it, and the padding erodes the first time someone asks the team to "try to beat it."
- Demanding a precise estimate before any design work has happened is asking for a number from inside the widest part of the cone of uncertainty, then holding people to it as if it came from the narrow end.
- Skipping re-estimation after a scope change and expecting the original plan to still hold.

## Related
[definition-of-done-and-quality-gates](definition-of-done-and-quality-gates.md), [dora-metrics-and-measuring-quality](dora-metrics-and-measuring-quality.md)

## Sources
- Extreme Programming Explained, Kent Beck (1999, 2nd ed. 2004) — the planning game
- Software Estimation: Demystifying the Black Art, Steve McConnell (2006) — the cone of uncertainty
- Agile Estimating and Planning, Mike Cohn (2005) — relative estimation and story points

_Created using Anthropic Claude._
