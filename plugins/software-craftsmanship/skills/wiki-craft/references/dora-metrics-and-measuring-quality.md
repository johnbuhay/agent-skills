# DORA Metrics and Measuring Quality
Four outcome metrics from the DORA research program measure how well a team actually delivers software, instead of how busy it looks.

## Key ideas
- The DORA (DevOps Research and Assessment) research, published through the State of DevOps reports and the book Accelerate, identified four key metrics that together describe software delivery performance: deployment frequency, lead time for changes, change failure rate, and time to restore service.
- Deployment frequency and lead time for changes measure throughput — how often the team ships and how quickly a committed change reaches production. Change failure rate and time to restore service measure stability — how often a change causes a failure and how fast the team recovers when it does.
- The research's most counterintuitive and most cited finding is that throughput and stability are not a trade-off: the highest-performing teams in the data were fast and stable at the same time, which contradicted the older assumption that moving faster necessarily means breaking more things.
- These are outcome metrics — they describe what the delivery system actually produced — as opposed to activity metrics like lines of code written, tickets closed, or hours logged, which describe effort without describing effect.
- Any single metric, optimized in isolation, can be gamed: chasing deployment frequency by shipping trivial or unverified changes will tend to drag change failure rate up, and chasing a low change failure rate by freezing deploys will tend to drag deployment frequency down. The four metrics are meant to be read together specifically so that gaming one shows up as a problem in another.
- These delivery-system metrics are a different category entirely from code-level metrics like cyclomatic complexity or test coverage percentage: those measure properties of the artifact (how complex a function is, what fraction of lines a test touches) and say nothing directly about whether the team can ship it safely and quickly; a codebase can have excellent coverage numbers and still ship slowly and unreliably if the delivery process around it is broken.

## How to apply
1. Instrument the four metrics directly from the deployment pipeline and incident tracker rather than estimating them by survey, so the numbers reflect what actually happened.
2. Track all four together on one view; a change in one metric should always be read alongside the others before drawing a conclusion.
3. Use deployment frequency and lead time to find where batches are too large or feedback loops too slow (see trunk-based-development-and-ci), and change failure rate and time to restore to find where testing, review, or rollback mechanisms are too weak.
4. Treat code-level metrics (coverage, complexity) as inputs that might explain a DORA metric moving, not as substitutes for measuring the delivery system directly.
5. Avoid turning any one of the four into an individual or team performance target; they describe a system, and optimizing one person's contribution to one number distorts the system around them.

## Watch out for
- Reporting deployment frequency alone as a win while change failure rate quietly climbs is exactly the gaming pattern the four-metric framework was designed to expose.
- Benchmarking a team against industry "elite performer" bands without accounting for genuinely different constraints (regulated environments, embedded/firmware release cycles) can produce a demoralizing and meaningless comparison.
- High test coverage or low cyclomatic complexity numbers are not evidence of good delivery performance on their own; check them against the actual DORA metrics before concluding the codebase quality is translating into delivery outcomes.
- Measuring time to restore service only for customer-visible outages misses the smaller failures that also cost the team time and that the metric is meant to surface.

## Related
[trunk-based-development-and-ci](trunk-based-development-and-ci.md), [continuous-delivery-and-feature-flags](continuous-delivery-and-feature-flags.md), [definition-of-done-and-quality-gates](definition-of-done-and-quality-gates.md)

## Sources
- Accelerate, Nicole Forsgren, Jez Humble, Gene Kim (2018)
- The DORA State of DevOps reports (dora.dev)

_Created using Anthropic Claude._
