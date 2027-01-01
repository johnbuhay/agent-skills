# Architecture Decision Records (ADRs)
Write down the "why" behind a hard-to-reverse decision at the moment you make it, in a short fixed format, so the reasoning survives even after the code around it changes.

## Key ideas
- An ADR captures a single architecturally significant decision: title, status (proposed/accepted/superseded), context (the forces and constraints that made this a real decision), decision (what was chosen, stated plainly), and consequences (what becomes easier, harder, or newly possible as a result, including the downsides accepted).
- The format is deliberately lightweight — a page or less, written at decision time by whoever made the call, not a formal design document produced after the fact by someone else.
- Code and tests show what the system does and tell you it behaves correctly, but neither one explains why a path was chosen over the alternatives that were considered and rejected. An ADR exists specifically to preserve that reasoning for the next person (often the same person, a year later) who wonders "why didn't we just do X instead?"
- ADRs are immutable once accepted: a later decision that reverses an earlier one adds a new ADR marked as superseding the old one, rather than editing history. This preserves the sequence of reasoning, including decisions that turned out to be wrong and why.
- A decision is worth an ADR when it has genuine alternatives that were seriously considered and it would be expensive or risky to reverse later (choice of a datastore, a cross-team API contract, a major library/framework swap, a security boundary). A decision with one obvious answer and low cost to change later usually isn't.
- Keeping ADRs in version control, next to the code they govern, means they travel with the codebase through forks, branches, and history the way a wiki page or ticket often doesn't.

## How to apply
1. Write the ADR when the decision is made, not weeks later from memory — capture the alternatives that were actually on the table and why they lost.
2. Keep it short: a paragraph of context, a sentence or two of decision, a short list of consequences (including accepted downsides) is usually enough.
3. Number and store ADRs together (e.g., `docs/decisions.md` or one file per decision) so they form a readable sequence over time.
4. When a later decision changes course, add a new ADR and mark the old one superseded rather than rewriting it.
5. Reference the relevant ADR number from commit messages, PRs, or code comments at the point the decision materially affects the code, so a reader can find the reasoning without guessing.

## Watch out for
- Writing an ADR for every decision, including routine ones with an obvious answer — this buries the decisions worth remembering in noise and nobody reads any of them.
- Treating ADRs as a change-approval gate or a place to pre-negotiate a decision, rather than a record of a decision already made.
- Editing an old ADR to match new reality instead of superseding it — this destroys exactly the historical reasoning the format exists to preserve.

## Related
[clean-architecture](clean-architecture.md), [anti-patterns-and-big-ball-of-mud](anti-patterns-and-big-ball-of-mud.md)

## Sources
- "Documenting Architecture Decisions," Michael Nygard (2011, article; widely cited as the origin of the modern lightweight ADR format) — https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions

_Created using Anthropic Claude._
