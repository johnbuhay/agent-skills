# Property-Based and Mutation Testing
Two techniques that test the tests: generate inputs instead of hand-picking them, and inject bugs instead of waiting for real ones, to find out whether your suite actually proves anything.

## Key ideas
- Property-based testing inverts the usual example-based approach: instead of asserting that specific inputs produce specific outputs, you state a property that should hold for any valid input (reversing a list twice returns the original list; encoding then decoding returns the original value; sorting never changes the number of elements) and a framework generates large numbers of varied, often adversarial inputs to try to falsify it.
- This catches edge cases a human wouldn't think to write by hand — empty collections, deeply nested structures, boundary numbers, unusual Unicode — because the generator explores the input space rather than relying on the author's imagination.
- When a property-based test fails, a good framework shrinks the failing input: it searches for the smallest or simplest input that still reproduces the failure, turning "it failed on this 400-element random list" into "it failed on the two-element list [0, -1]," which is far easier to debug.
- QuickCheck (originally for Haskell) popularized the approach and has ports across most mainstream languages; the core idea — generator plus property plus shrinking — transfers even where the specific library differs.
- Mutation testing measures the quality of a test suite rather than the quality of the code: a tool automatically creates many slightly broken copies of the production code (a "mutant" per change, e.g. flipping a `<` to `<=`, deleting a statement, negating a condition) and reruns the suite against each mutant.
- A mutant that still passes the suite is a "survivor" — it reveals a gap where the tests don't actually check the behavior that line affects, even though code coverage tools would show that line as "covered" simply because it executed during some test.
- Mutation testing is a complement to code coverage, not a replacement for it: coverage tells you code ran during a test, mutation testing tells you whether the test would have noticed if that code were wrong — the distinction "coverage measures that a line executed, not that its behavior was verified" is the entire point.

## How to apply
1. Reach for property-based tests for pure functions with clear invariants — serialization round-trips, mathematical operations, parsers, data-structure operations — where a general property is easy to state and example-based tests tend to multiply.
2. State the weakest property that's still useful first (e.g., "output length never exceeds input length") before attempting a full correctness property, which can be harder to express than the implementation itself.
3. Run mutation testing periodically (not on every commit, since it's typically much slower than the suite itself) against modules whose correctness matters most, and treat a high survival rate as a signal to strengthen assertions, not just add more tests.
4. When a mutant survives, read the specific mutation: it often points at an assertion that checks the right output's existence but not its exact value, or a condition's true branch that's tested without its false branch.
5. Don't aim for zero survivors everywhere — weigh the cost of writing a test to kill a given mutant against the real-world risk of that exact bug, especially for generated boilerplate or defensive code paths.

## Watch out for
- A badly chosen property (too weak, like only checking the output's type) gives false confidence just as easily as a badly chosen example — write the property as carefully as you would an assertion.
- Mutation testing's run time scales with both the suite's run time and the number of mutants, so running it over a whole large codebase on every change is usually impractical; scope it to critical modules or run it on a schedule.
- Treating a mutation score as a target to game (writing assertions that happen to kill mutants without meaningfully checking behavior) defeats the purpose in the same way chasing a coverage percentage does.

## Related
[test-pyramid-and-strategy](test-pyramid-and-strategy.md), [test-driven-development](test-driven-development.md), [test-doubles](test-doubles.md)

## Sources
- QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs, Koen Claessen and John Hughes (2000)
- xUnit Test Patterns: Refactoring Test Code, Gerard Meszaros (2007)

_Created using Anthropic Claude._
