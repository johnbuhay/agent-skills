# Contract and Consumer-Driven Testing
Let the consumer of an integration write down what it expects, let the provider verify against that expectation independently, and catch cross-service breakage without running the whole system end to end.

## Key ideas
- Full end-to-end integration tests across service boundaries solve a real problem (do these two services actually work together?) but badly: they're slow to run, require multiple real services up simultaneously, are flaky for reasons that have nothing to do with the integration itself (shared environment instability, ordering, timing), and typically only catch a broken contract late — after both sides have already been deployed somewhere a human notices.
- Contract testing decouples the two services' test suites while still verifying compatibility: each side is tested against a shared, explicit description of the interface (a contract) rather than against a live instance of the other side.
- Consumer-driven contracts flip the usual direction of authority: instead of the provider unilaterally publishing an API spec and consumers hoping they've implemented against it correctly, each consumer records the specific requests and responses it actually relies on, and that recorded expectation becomes a contract the provider must keep passing.
- This matters because a provider often serves many consumers who use different subsets of its API in different ways; a provider that only tests against its own idea of the contract can break a field or behavior that one specific consumer silently depended on, without ever seeing a failure until that consumer's system breaks in production.
- Tools like Pact operationalize this: a consumer-side test defines the exact interactions it needs and generates a contract file from them; that file is published somewhere the provider's build can fetch it; the provider's build replays the recorded requests against the real provider code and verifies the real responses still match what the consumer expects — all without the two services ever running against each other live.
- This sits deliberately between unit tests and full end-to-end tests: a contract test verifies the shape and content of a single interaction in isolation, fast and without a shared environment, while still giving real confidence about cross-service compatibility that a unit test alone can't provide.
- In a microservices or multi-team setting, consumer-driven contracts also function as a communication mechanism: a provider team can see, from the published contracts, exactly which consumers depend on which behaviors, which makes it safe to reason about whether a proposed change would break anyone before shipping it.

## How to apply
1. When two services you don't fully control together need to stay compatible, prefer recording the consumer's actual expectations as a contract over writing a shared end-to-end test that spins up both.
2. Keep each contract scoped to interactions a consumer genuinely uses — don't let contract tests balloon into a mirror of the provider's entire API surface, which reintroduces the coupling you were trying to avoid.
3. Run the consumer-side contract generation in the consumer's own pipeline, and run provider-side contract verification in the provider's pipeline against every contract currently published by its consumers, so a provider change that breaks a contract fails that provider's own build before it ships.
4. Version and publish contracts somewhere both teams' pipelines can reach (a broker or shared artifact store) so a provider can discover all currently active consumer expectations, not just the ones its own team remembers.
5. Keep a thin layer of true end-to-end tests for the handful of critical cross-service journeys where you want confidence about more than one interaction at a time — contract tests replace most integration tests, not all system-level confidence.

## Watch out for
- Writing contracts after the fact from the provider's perspective (provider-driven) loses the main benefit: the point is that each consumer's real usage drives what gets verified, not the provider's assumption about what consumers need.
- Contracts that go stale because a consumer stopped maintaining its pact file give false confidence — a provider build that no longer sees a consumer's updated expectations can pass while silently breaking that consumer.
- Contract tests verify interface compatibility, not full business-logic correctness across the integration; don't treat a fully green contract suite as a substitute for the handful of end-to-end tests that check a critical journey still works in practice.

## Related
[test-doubles](test-doubles.md), [test-pyramid-and-strategy](test-pyramid-and-strategy.md)

## Sources
- Consumer-Driven Contracts: A Service Evolution Pattern, Ian Robinson (martinfowler.com)
- pact.io (Pact documentation)

_Created using Anthropic Claude._
