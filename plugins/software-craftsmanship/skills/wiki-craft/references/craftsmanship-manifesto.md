# Software Craftsmanship Manifesto
Writing code that works is the entry fee, not the goal; the craftsmanship movement asks for well-made software, built by people who keep getting better at the trade, together.

## Key ideas
- In 2009 a group of practitioners wrote a short addendum to the Agile Manifesto, structured the same way: for each of the Agile Manifesto's four values, they add a further value that matters "not only ... but also". This is a deliberate act of continuity, not a replacement.
- Not only working software, but also well-crafted software. Software can pass its tests and demo well while still being a mess underneath that nobody can safely extend; the craftsmanship addition says internal quality is part of the deliverable, not a nice-to-have.
- Not only responding to change, but also steadily adding value. Agility that only reacts to the next request can drift without ever compounding; craftsmanship asks that each iteration leave the codebase and the product measurably better, not just different.
- Not only individuals and interactions, but also a community of professionals. Skill is grown and checked socially: pairing, code review, mentoring, and shared venues (user groups, open source, internal guilds) spread practice faster than any individual can learn alone, and they hold people to a standard.
- Not only customer collaboration, but also productive partnerships. A craftsman pushes back on a customer's unreasonable request in the customer's own interest (an unmaintainable shortcut that will cost them later), the way a trusted contractor would — collaboration plus the backbone to say "that will hurt you."
- The movement informally borrows the medieval guild progression: apprentice (still learning the basics, works under supervision), journeyman (independently competent, broadening experience by working in different contexts), master (not "knows everything" but has internalized judgment and actively teaches). It is a lens for career growth and mentoring structure, not a formal certification.
- The manifesto exists because "agile" had, by the late 2000s, been diluted by many teams into process ceremony (standups, points, sprints) with no guarantee of code quality; craftsmanship re-anchors the conversation on the artifact itself and the skill of the people producing it.

## How to apply
1. When scoping work, treat "well-crafted" as an acceptance criterion alongside "working": tests pass AND the code is something you'd be glad to inherit.
2. Protect time for steady value-adding work (refactoring, paying down debt, improving tooling) inside each iteration rather than only after a crisis.
3. Build the professional community deliberately: pair, review every change, run or attend practice sessions (code katas, brown-bag talks), and mentor newer engineers explicitly rather than by osmosis.
4. When a stakeholder asks for something that will cost them later (no tests, a hack bypassing an invariant), say so plainly and offer the trade-off — that is the "productive partnership," not silent compliance or unilateral refusal.
5. Use apprentice/journeyman/master as a conversation starter in 1:1s and onboarding: what stage is this person at, and what experience moves them to the next one?

## Watch out for
- Treating craftsmanship as a license for gold-plating or perfectionism on low-value code; the manifesto is about professionalism and sustainable pace, not maximizing elegance regardless of cost.
- Using "master" as a gatekeeping title or ego marker; in practice it describes someone still learning who has also taken responsibility for teaching others, not an endpoint.
- Assuming the manifesto supersedes or competes with Agile values — it explicitly extends them, so citing it to justify ignoring iteration or customer feedback misreads its intent.

## Related
[simple-design](simple-design.md), [technical-debt](technical-debt.md)

## Sources
- Manifesto for Software Craftsmanship (2009) — https://manifesto.softwarecraftsmanship.org/
- The Clean Coder, Robert C. Martin (2011)
- Apprenticeship Patterns, Dave Hoover and Adewale Oshineye (2009)

_Created using Anthropic Claude._
