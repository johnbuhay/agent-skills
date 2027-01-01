# Simple Design
Kent Beck's four rules give simplicity a testable definition and a strict priority order, so "simple" stops being a matter of taste.

## Key ideas
- The four rules, in priority order, each one a tie-breaker for the ones below it: (1) passes all the tests, (2) reveals its intent, (3) contains no duplication, (4) has the fewest elements. A design that satisfies a higher rule wins even if it scores worse on a lower one.
- "Passes the tests" comes first on purpose: a design with no verified behavior is not a candidate at all, no matter how elegant. Everything else is a refinement applied to something already known to work.
- "Reveals intention" outranks "no duplication" and "fewest elements" because code is read far more often than it is written; a reader who can't tell what a piece of code is for has to reverse-engineer it every single time, which is a recurring cost the author pays once and everyone else pays forever.
- Rule 3 (no duplication) is really about knowledge, not text — see DRY — but at the mechanical level it means: if two pieces of logic would have to change together for the same reason, merge them; if they'd change for different reasons, leave them alone even if they currently look similar.
- Rule 4 (fewest elements) is deliberately last. It exists to stop rules 2 and 3 from being used to justify unlimited abstraction — every class, interface, or parameter added to "reveal intent" or "remove duplication" is also a cost, and the simplest design is the one with the least total machinery that still satisfies the first three rules.
- YAGNI ("you aren't gonna need it") is the forward-looking partner to rule 4: don't build a hook, config option, or abstraction for a requirement you expect but don't have yet. The cost of building it too early (wrong shape, maintenance burden, cognitive load) usually exceeds the cost of adding it later when the real requirement shows up.
- The rule of three is a practical trigger for when an abstraction has been earned: tolerate duplication the first time, note it the second time, and extract the abstraction on the third occurrence, once you can see the actual shared shape rather than guessing at it. Abstracting after one or two occurrences risks building the wrong generalization, which is harder to undo than duplication was.

## How to apply
1. When reviewing a design, walk the four rules top to bottom and stop at the first one that is violated — don't skip ahead to arguing about naming if the tests don't pass yet.
2. When two designs tie on the first two rules, prefer the one with less duplication; when they still tie, prefer the one with fewer moving parts (classes, parameters, layers, flags).
3. Before adding a parameter, interface, or configuration knob for a future case, ask whether you have a real second use today. If not, build the concrete version and leave a note, not a hook.
4. When you see similar-looking code a second time, resist extracting yet — write down the suspicion and wait for the third instance to confirm the shape of the actual shared abstraction.
5. Refactor toward "reveals intention" by renaming and restructuring, not by adding comments — a comment explaining unclear code is a sign the code should be rewritten, not annotated.

## Watch out for
- Using "no duplication" to justify merging code that merely looks similar today but represents unrelated decisions that will need to diverge — this creates false coupling that's worse than the duplication it removed.
- Over-applying "fewest elements" to produce code that's compact but opaque; fewest elements is subordinate to revealing intent, not a license to golf the code.
- Treating YAGNI as an excuse to skip design thinking entirely — YAGNI defers concrete speculative features, it does not forbid choosing an extensible shape when you already have good evidence (not just a guess) that extension is coming.
- Waiting past three occurrences out of a purist "avoid abstraction" stance; by the fourth copy, duplicated logic is actively costing more in drift risk than a modest abstraction would cost in complexity.

## Related
[craftsmanship-manifesto](craftsmanship-manifesto.md), [dry-yagni-and-composition](dry-yagni-and-composition.md), [technical-debt](technical-debt.md), [solid-principles](solid-principles.md)

## Sources
- Extreme Programming Explained, Kent Beck (1999, 2nd ed. 2004)
- Refactoring, Martin Fowler (1999, 2nd ed. 2018)
- martinfowler.com — https://martinfowler.com/bliki/BeckDesignRules.html

_Created using Anthropic Claude._
