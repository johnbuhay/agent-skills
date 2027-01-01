# Test Doubles
A vocabulary of five distinct stand-ins for a real dependency, each trading realism for control in a different way.

## Key ideas
- Dummy: a value passed only to satisfy a parameter list or constructor; the test never expects it to be used, so its behavior (if any) is irrelevant.
- Stub: supplies canned answers to calls made during the test, with no verification of how it was called; it exists to make the system under test produce a result, not to check behavior on the stub itself.
- Fake: a working, lighter-weight implementation of the real dependency (an in-memory database standing in for a real one) — it behaves correctly enough to be trusted for the test, but takes a shortcut (no persistence, no network) that makes it unsuitable for production.
- Spy: a stub that also records what was called, how many times, and with what arguments, so the test can make assertions about those calls after the fact.
- Mock: pre-programmed with expectations about which calls it should receive, in what order, and fails the test itself if those expectations aren't met — the verification is built into the double rather than bolted on afterward by the test.
- The classicist (Detroit school) style favors real objects and fakes wherever practical, mocking only expensive or nondeterministic edges (the network, the clock, external services), and asserts on the state produced by the system under test.
- The mockist (London school) style isolates each unit completely, replacing every collaborator with a mock and asserting on the interactions (which methods were called, in what order) rather than on resulting state, which supports top-down, outside-in design but couples tests tightly to implementation structure.
- Over-mocking creates tests that encode the current internal structure of the code: tests stay green through a refactor that breaks real behavior, or break on a harmless internal rename, because the double only ever verified that method X was called with argument Y, not that the collaboration produced a correct outcome.

## How to apply
1. Name which kind of double a given test actually needs before reaching for a mocking framework — most tests need stubs or fakes, not mocks.
2. Prefer fakes for anything your team owns and uses often (a repository, a cache); write it once, keep it accurate, and reuse it across the suite.
3. Reserve mocks (interaction verification) for cases where the interaction itself is the behavior you're testing — e.g., verifying a notification was sent — not as a default substitute for every dependency.
4. In a mockist-style test, keep assertions on calls that matter to the contract (what was sent, not necessarily how many internal hops occurred) so refactors inside a collaborator don't break unrelated tests.
5. Periodically run key workflows against real or near-real collaborators (fakes or an integration test) to confirm that a suite full of doubles isn't quietly diverging from reality.

## Watch out for
- A test suite that is "green" because every dependency is mocked to return what the code expects proves nothing about whether the real integration works; pair heavy unit-level mocking with some integration coverage.
- Mocking types you don't own (third-party libraries) tends to encode assumptions about their behavior that can silently go stale when the library changes; prefer a thin adapter you do own and fake that instead.
- Classicist and mockist styles produce different test suites for the same code; mixing them inconsistently across a codebase makes tests harder to read and reason about as a set.

## Related
[test-driven-development](test-driven-development.md), [test-pyramid-and-strategy](test-pyramid-and-strategy.md), [contract-and-consumer-driven-testing](contract-and-consumer-driven-testing.md)

## Sources
- xUnit Test Patterns: Refactoring Test Code, Gerard Meszaros (2007)
- Growing Object-Oriented Software, Guided by Tests, Steve Freeman and Nat Pryce (2009)

_Created using Anthropic Claude._
