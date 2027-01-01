# Test-Driven Development
Write a failing test before the code that satisfies it, then let the discomfort of a red test drive both the design and the implementation.

## Key ideas
- The cycle is Red-Green-Refactor: write a small test that fails (red) because the behavior doesn't exist yet, write the minimum code to pass it (green), then clean up the result without changing behavior (refactor), and repeat.
- A failing test must fail for the right reason. If it fails because of a typo or a missing import rather than a missing assertion, it hasn't told you anything, so run it red before you make it green.
- "Fake it till you make it" is a legitimate first move: return the literal constant the test expects, prove the harness works end to end, then generalize in small steps as more tests arrive. This keeps every step provably correct instead of trusting a large leap of implementation.
- Triangulation forces generalization honestly: when a single test could be satisfied by a hard-coded answer, add a second test case with different inputs so that only a genuinely general implementation makes both pass. You only generalize as far as the tests demand, never further.
- TDD is a design technique, not just a safety net. Writing the test first means you write the calling code before the implementation exists, so you experience the API as a consumer would — awkward argument orders, missing seams, and poor names show up immediately rather than after the fact.
- Each red-green-refactor loop should be minutes, not hours. Long gaps between a failing test and a passing one mean the step was too big; shrink it.
- The test list (a running scratch list of behaviors still to cover, additional edge cases, and cleanup ideas) keeps you from trying to hold the whole problem in your head while focused on one small step.

## How to apply
1. Before writing any production code, write one small test that names the next behavior you want and watch it fail.
2. Write just enough code to pass that test, including faking the answer if that's the fastest honest path to green.
3. Run the whole suite; once green, refactor the production code and the test code for clarity and remove duplication, keeping the suite green throughout.
4. Add a second, differently-shaped test case (triangulate) whenever you're tempted to hard-code, and generalize only as far as that forces you.
5. Commit at each green state (or keep it in a state you could commit), so you always have a known-good point to return to if the next step goes wrong.
6. Keep a running list of untested behaviors and edge cases you think of mid-flow instead of chasing them immediately, so one TDD cycle stays focused on one behavior.

## Watch out for
- Writing a batch of tests after the implementation and calling it TDD skips the design feedback; the point is that the test existing first changes how you build the API.
- Skipping the refactor step lets duplication and awkward names accumulate under a safety net nobody uses; the cycle has three parts, not two.
- Testing through excessive mocking of collaborators to keep units "pure" can produce tests that pass while the integrated system doesn't work — keep enough real collaboration to still answer "does it actually work."
- Treating TDD as a silver bullet for design on its own; it exposes awkward APIs but doesn't substitute for thinking about architecture at a larger scale.

## Related
[test-doubles](test-doubles.md), [test-pyramid-and-strategy](test-pyramid-and-strategy.md), [refactoring-discipline](refactoring-discipline.md), [legacy-code-and-characterization-tests](legacy-code-and-characterization-tests.md)

## Sources
- Test-Driven Development: By Example, Kent Beck (2002)

_Created using Anthropic Claude._
