# Simplicity
Simple systems fail less, are fixed faster and are easier to test, so SREs defend simplicity end to end.

## Key ideas
- The job is balancing change and stability. Throwaway exploratory code can be loose; production code should be dull and predictable.
- Separate essential complexity (inherent in the problem) from accidental complexity (introduced by choices). Attack the second.
- Complexity grows unless someone pushes back, and its cost lands on people other than whoever added it.
- SREs see the whole system, so they are well placed to notice, for example, that new retries in one component overload a database and destabilise the whole system.
- A complex system that works has usually grown from a simple system that worked (Gall's law).

## Practices
- Delete dead code. Commented-out blocks and permanently disabled flags are hazards; version control already keeps history.
- Treat new lines and features as a liability that must earn their place.
- Keep APIs small and versioned, and prefer explicit structured types over free-form key/value bags.
- Keep components loosely coupled with one clear purpose each; avoid catch-all "util" services.
- Release small batches so the effect of each change is visible.
- Standardise on one way to do common things and one shared platform; migrate incrementally, with value at each step.

## Measuring complexity
Code metrics such as cyclomatic complexity exist; system-level ones are weak. Usable proxies: time to get a new person on-call, time to explain the architecture, number of ways to configure the same thing, number of distinct configurations and versions in production, and system age (users come to depend on every quirk).

## How to apply
1. Draw the system, and keep the diagrams current. Have new on-callers draw it.
2. Look for retry amplification, cycles in dependencies (which can make a cold start impossible), and the same data fetched twice.
3. Have SRE review major design documents for how they change the whole.
4. Staff simplification as real work. The workbook suggests reserving something like 10% of project time, and rewarding deletion as much as launches.
5. If splitting a team, keep a few people with whole-stack knowledge.
6. Allow-list who may depend on critical low-level services.

## Watch out for
- Rewrites chase a moving target and carry a migration with two systems in service. Compare the new design with what the old one would become given the same effort, not with the old one today.
- Wide APIs with many users are very costly to migrate.
- A narrowly scoped team may lose the motivation or reach to drive cross-system cleanup.

## Related
[toil](toil.md), [automation](automation.md), [release-engineering](release-engineering.md), [non-abstract-design](non-abstract-design.md), [cascading-failures](cascading-failures.md), [configuration](configuration.md)

## Sources
- https://sre.google/sre-book/simplicity/
- https://sre.google/workbook/simplicity/

_Created using Anthropic Claude._
