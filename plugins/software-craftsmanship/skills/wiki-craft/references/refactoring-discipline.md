# Refactoring Discipline
Refactoring is the disciplined act of changing a program's internal structure without changing what it observably does — and it only stays safe if you never mix it with adding behavior in the same step.

## Key ideas
- Martin Fowler's definition is precise: refactoring changes the internal structure of code (names, organization, duplication, the shape of a class or function) while preserving external behavior exactly — inputs still produce the same outputs, the system's observable contract doesn't move.
- Refactoring and adding behavior are two different activities that must not happen in the same commit or even the same short stretch of work: when you're adding a feature, resist the urge to also clean up the surrounding code at the same time, and when you're refactoring, resist the urge to sneak in a behavior improvement. Mixing them means that if something breaks, you can't tell which change caused it.
- The practical discipline is to move in small, individually verifiable steps, running the test suite after each one and keeping it green throughout; a refactor is "safe" exactly because you never spend more than a few minutes between one green state and the next.
- A code smell is a symptom, not a diagnosis — a surface-level sign (a long method, a long parameter list, duplicated logic, a class that knows too much about another class's internals) that something in the structure is making change harder than it needs to be, without itself telling you the fix.
- Fowler's refactoring catalog pairs named smells with named refactorings: a long method suggests Extract Method, duplicated code suggests Extract Method or Pull Up Method, a parameter list that keeps growing suggests Introduce Parameter Object, a class reaching into another's internals too often suggests Move Method. The value of naming both sides is that a team can talk about "extract this" as a shared, well-understood move rather than reinventing the edit each time.
- Refactoring is justified by the problem it's solving right now, not performed as housekeeping for its own sake: the usual trigger is that you're about to add a feature or fix a bug and the existing structure is making that harder than it should be, so you refactor first to make the change easy, then make the easy change.
- Automated, IDE-supported refactorings (rename, extract, inline) are safer than hand-editing the same transformation because the tool guarantees every reference is updated consistently; prefer them when available over manual find-and-replace.

## How to apply
1. Before changing behavior, check whether the current structure makes the change awkward; if so, refactor first until the change would be easy, verifying behavior is unchanged at each step, then make the behavior change separately.
2. Keep refactoring steps small enough that you could describe each one as a single named move (Extract Method, Rename, Inline Variable) rather than a vague "cleaned things up."
3. Run the test suite (or add characterization tests first if none exist) before and after each step; never let more than one unverified step accumulate.
4. When you notice a smell while working on something else, either fix it immediately if it's small and in your path, or note it and move on — don't let an unrelated cleanup balloon the scope of the current change.
5. Commit refactoring steps separately from behavior changes, even if both end up in the same pull request, so a reviewer (or future you) can tell which commit changed behavior and which only changed structure.

## Watch out for
- "Refactoring" a module while also changing what it does, then describing the whole thing as a refactor, removes the safety the word is supposed to signal — reviewers and the test suite can no longer rely on behavior being unchanged.
- Big-bang refactors that touch many files in one pass before running tests again lose the incremental verification that makes refactoring safe in the first place; if something breaks, you're back to debugging a large diff.
- Refactoring without any test suite in place is not refactoring in the disciplined sense — it's just hoping; add characterization tests first (see legacy code) if the behavior isn't already pinned down.

## Related
[legacy-code-and-characterization-tests](legacy-code-and-characterization-tests.md), [test-driven-development](test-driven-development.md), [test-pyramid-and-strategy](test-pyramid-and-strategy.md), [technical-debt](technical-debt.md)

## Sources
- Refactoring: Improving the Design of Existing Code, Martin Fowler (1999, 2nd ed. 2018)

_Created using Anthropic Claude._
