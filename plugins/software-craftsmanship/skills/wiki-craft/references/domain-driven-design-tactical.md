# Domain-Driven Design: Tactical Building Blocks
Give each kind of domain object a name that matches how it actually behaves — identity-bearing entity, immutable value, transactional aggregate, past-tense event, or stateless service — so the code reads like the domain instead of like a generic data model.

## Key ideas
- An entity is defined by a continuous identity that persists through change — a Customer is still "the same" customer after changing their address. Two entities with identical attributes are still different entities if their identity differs.
- A value object is defined entirely by its attributes, has no identity of its own, and should be immutable — two Money objects worth $10 are interchangeable, and "changing" one really means replacing it with a new one. Preferring value objects over entities wherever identity doesn't matter removes a whole class of mutable-state bugs.
- An aggregate is a cluster of entities and value objects treated as one consistency boundary; the aggregate root is the single entity through which the outside world is allowed to reach into the cluster. Invariants that must hold true at all times are enforced by the root, not scattered across the objects inside it.
- One transaction should touch at most one aggregate. If a use case seems to need to atomically modify two aggregates at once, that's usually a sign either the aggregate boundary is drawn wrong, or the two changes should be coordinated via a domain event and eventual consistency instead of a single transaction.
- A domain event records something that happened in the domain, named in the past tense ("OrderShipped," not "ShipOrder"), and is how aggregates and bounded contexts communicate without being directly coupled to one another's internals.
- A repository gives the illusion of an in-memory collection of aggregates (add, remove, find-by-id) while hiding the actual persistence mechanism behind it — the domain code never sees SQL, an ORM session, or a table.
- A domain service holds an operation that is a first-class domain concept but doesn't naturally belong to any single entity or value object (e.g., "transferring funds between two accounts"); it should still be named and modeled in domain terms, not become a dumping ground for miscellaneous logic.

## How to apply
1. For each domain noun, ask whether it needs identity over time (entity) or is just a measured/described value (value object), and default to value object when in doubt.
2. Draw aggregate boundaries around the invariants that truly must be atomic right now; keep aggregates as small as the invariants allow, since smaller aggregates mean less lock contention and simpler transactions.
3. Model cross-aggregate consequences as domain events published by the root that changed, consumed asynchronously by whatever needs to react.
4. Put all persistence access behind a repository interface per aggregate root; never give calling code a way to fetch or mutate an aggregate's internals directly.
5. When logic doesn't fit on an entity or value object, name it as an explicit domain service rather than bolting it onto an unrelated class or stuffing it into a generic "helper."

## Watch out for
- Anemic domain model: entities that are just data bags (getters/setters) with all the actual logic living in separate "service" classes — this throws away the main benefit of the tactical patterns, which is behavior living next to the data it protects.
- Aggregates drawn too large "to be safe," which then serializes unrelated writes against each other and kills concurrency.
- Repository interfaces that leak the underlying query mechanism (e.g., accepting a SQL fragment or an ORM query object as a parameter) — that's a repository in name only.

## Related
[domain-driven-design-strategic](domain-driven-design-strategic.md), [hexagonal-ports-and-adapters](hexagonal-ports-and-adapters.md), [clean-architecture](clean-architecture.md)

## Sources
- Domain-Driven Design: Tackling Complexity in the Heart of Software, Eric Evans (2003)
- Implementing Domain-Driven Design, Vaughn Vernon (2013)

_Created using Anthropic Claude._
