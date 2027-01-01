# Legacy Code and Characterization Tests
Legacy code is simply code without tests — age and quality are beside the point — and the safe way into it is to pin down what it currently does before you try to change what it should do.

## Key ideas
- Michael Feathers's definition deliberately ignores how old or how well-written the code is: code without a test suite is legacy code because you cannot make a change to it and know quickly whether you broke something, which is the practical problem that matters.
- A characterization test records the system's actual current behavior, inputs and all, not its intended or correct behavior — you run the code, observe what it does (including surprising or arguably wrong behavior), and write an assertion that locks that observed behavior in place.
- The purpose of a characterization test is narrow and deliberate: give yourself a safety net before you touch code you don't fully understand, so that if a refactor or fix accidentally changes something else, the test catches it immediately instead of weeks later.
- A seam is a place in the code where you can alter behavior without editing the code in that exact spot — a function parameter, an interface, a build-time configuration switch, a dependency that can be swapped at a boundary. Seams are what make untestable code testable: they let you substitute a fake or a stub for an expensive or unavailable dependency (a database, a clock, a network call) without rewriting the logic you actually want to test.
- Finding a seam often means doing the smallest, safest possible edit first — extracting a method, introducing a parameter, or exposing a constructor — purely to create a point where a test can intervene, before attempting the "real" change you set out to make.
- Large, risky changes to legacy code become tractable by breaking dependencies incrementally: wrap or extract the piece you need to change behind a seam, write characterization tests that lock in its current behavior through that seam, then make the change and watch which characterization tests need to be updated (deliberately) versus which ones break (a warning).
- This approach reframes "I need to understand this whole module before I touch it" into "I need enough tests around the part I'm touching to know if I broke it" — a much more achievable bar, especially under time pressure.

## How to apply
1. Before changing unfamiliar or untested code, find or create a seam that lets you isolate the piece you're about to touch from its most expensive or unpredictable dependencies.
2. Write characterization tests through that seam: call the existing code, observe its actual output for a range of inputs, and assert exactly that output — even if part of it looks like a bug, note it rather than "fixing" it as part of this safety net.
3. Run the characterization tests to confirm they pass against the unmodified code; a red characterization test before you've changed anything means you mis-transcribed the current behavior, not that you found a bug.
4. Make your intended change in a small step, then rerun the characterization tests: an expected, understood change in one test's assertion is fine; an unexpected failure elsewhere is the safety net doing its job.
5. Once confidence is established and real tests describing desired behavior exist, retire or narrow characterization tests that were only ever meant to be scaffolding — they lock in current behavior, not correct behavior, so don't let them fossilize bugs as permanent requirements.

## Watch out for
- Treating a characterization test as a specification of correct behavior rather than a temporary safety net can enshrine a bug as "expected behavior" indefinitely.
- Trying to add full unit-test coverage before making any change at all is usually too large a task to finish; scope characterization tests to the seam around the specific change, not the whole module.
- Introducing a seam by doing a large restructuring in one step defeats the purpose — the point is a small, low-risk edit that creates a point of control, done separately from the behavior change it enables.

## Related
[refactoring-discipline](refactoring-discipline.md), [test-driven-development](test-driven-development.md), [test-doubles](test-doubles.md)

## Sources
- Working Effectively with Legacy Code, Michael Feathers (2004)

_Created using Anthropic Claude._
