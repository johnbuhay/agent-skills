# Test Pyramid and Strategy
Shape your test suite like a pyramid — many cheap, fast unit tests at the base, fewer integration tests in the middle, and a thin layer of end-to-end tests at the top — or pay for it in slow, flaky feedback.

## Key ideas
- Each layer trades speed and isolation for realism and confidence. Unit tests run in milliseconds, point precisely at the failing line, and never touch the network or a real database, but they can't prove the pieces work together. End-to-end tests exercise the real system as a user would, but they are slow, often depend on shared environments, and fail for reasons unrelated to the code under test (timing, test-environment flakiness, unrelated service outages).
- The pyramid shape is a recommendation about proportion, not a rule that every layer must exist for every project: it argues that because higher layers are slower and less reliable per test, you should rely on them for less of your coverage, not for most of it.
- The "ice cream cone" anti-pattern is the inverted pyramid teams drift into: heavy reliance on manual or end-to-end UI tests, a thin middle layer, and few or no unit tests — usually because unit tests were added late, after the design already made units hard to isolate, so end-to-end tests felt like the only way to get coverage at all.
- A test belongs at the lowest layer that can actually verify the behavior in question. Push logic-heavy decisions (pricing rules, validation, state machines) down to unit tests where they're cheap to cover exhaustively; reserve integration and end-to-end tests for confirming that the pieces are wired together correctly, not for re-deriving every business rule.
- Flaky tests at any layer, but especially at the top, erode trust in the whole suite — once a team learns to re-run a failing build "because it's probably flaky," the suite stops being a reliable signal and failures get ignored.
- The right mix depends on what's changing: a refactor confined to one module's internals needs unit-test confidence; a change to how two services communicate needs integration or contract coverage; a change to a critical user journey justifies one end-to-end test, not dozens.

## How to apply
1. For new logic, default to a unit test exercising it directly and in isolation; only add an integration or end-to-end test if the risk is specifically about wiring, configuration, or cross-system behavior that a unit test can't see.
2. When a bug escapes to production, ask which layer should have caught it and add a test at that layer first — don't reflexively add an end-to-end test for every bug regardless of its nature.
3. Keep the top layer small and deliberately curated: cover the handful of journeys whose breakage would be a real incident, not every possible path through the UI or API.
4. Budget layers by run time and ownership: unit tests should run on every save or commit, integration tests on every PR, end-to-end tests on a slower cadence (pre-merge gate or scheduled), and treat a growing end-to-end suite's runtime as a warning sign.
5. When you find yourself writing an end-to-end test because a unit test "can't" reach the behavior, look for the missing seam or interface that would let a lower-level test exercise it instead.

## Watch out for
- Chasing a numeric coverage target by adding shallow, assertion-light unit tests increases the base of the pyramid without increasing real confidence — this is a different failure mode from the ice-cream-cone problem but makes a suite's numbers misleading in the same way.
- Treating the pyramid as prescribing a fixed ratio for all projects ignores that a thin orchestration service with little logic may rightly have more integration tests than unit tests relative to its own size.
- Deleting a flaky top-layer test instead of fixing or demoting it quietly erases a coverage gap rather than closing it.

## Related
[test-doubles](test-doubles.md), [property-based-and-mutation-testing](property-based-and-mutation-testing.md), [contract-and-consumer-driven-testing](contract-and-consumer-driven-testing.md), [test-driven-development](test-driven-development.md)

## Sources
- Succeeding with Agile: Software Development Using Scrum, Mike Cohn (2009)
- martinfowler.com/articles/practical-test-pyramid.html

_Created using Anthropic Claude._
