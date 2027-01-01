# Clean Architecture
Keep source-code dependencies pointing inward toward business rules, so frameworks, databases and UI become replaceable details instead of the foundation everything else is built on.

## Key ideas
- The Dependency Rule: a source file may depend only on things at the same level or further in, never further out. Inner circles (entities, use cases) know nothing about outer ones (web frameworks, ORMs, UI).
- Four rough layers, from innermost: enterprise-wide business rules (entities), application-specific business rules (use cases), interface adapters (controllers, presenters, gateways that translate between use cases and the outside world), and frameworks/drivers (web framework, database, devices) at the very edge.
- Data crossing a boundary is a plain structure, never a framework type or ORM entity. Passing a web-framework request object into a use case drags the framework inward and breaks the rule.
- Where a dependency must run the "wrong" way for practical reasons (an inner-layer interface the outer layer implements), invert it: define the interface where the business logic needs it, implement it outside. This is the Dependency Inversion Principle applied at the architecture scale.
- "Screaming architecture": the top-level package/directory layout should announce what the system does (place-order, process-payment) rather than what it's built with (controllers/, models/, views/). A framework is a tool the architecture uses, not a structure it conforms to.
- Clean Architecture, Hexagonal (Ports and Adapters), and Onion Architecture are the same underlying idea described by different authors: isolate the core domain and push volatile technology choices to the edges, differing mainly in diagram shape and vocabulary, not in substance.
- Because the core has no outward dependencies, it can be exercised in tests without a web server, a real database, or any UI — speed and confidence come largely for free.

## How to apply
1. Identify your entities and use cases first, independent of any delivery mechanism or storage choice; write them as plain code with no framework imports.
2. Push every framework, database driver, HTTP client, or UI toolkit import to the outermost layer, behind an interface the inner layers define.
3. When adding a feature, ask which layer a new piece of logic belongs to before writing it — most bugs of this kind are "business rule" code accidentally written inside a controller or a repository implementation.
4. Name top-level packages/directories after what the system does, not after the framework or pattern used to build it.
5. When you must break the rule (e.g., an ORM's base class touching an entity), isolate the breakage to one clearly marked adapter rather than letting it spread.

## Watch out for
- Treating this as "more layers is always better." A small CLI tool or script does not need four formal layers; apply the dependency direction, not the full layer count, proportional to the system's expected lifetime and complexity.
- Leaking framework types (e.g., an HTTP request/response object, an ORM model) into use cases "just this once" — it compounds and the use case becomes untestable without the framework.
- Confusing "layers" with "modules." A layered monolith can still have everything coupled through database tables; the Dependency Rule is about source dependencies, not deployment topology.

## Related
[hexagonal-ports-and-adapters](hexagonal-ports-and-adapters.md), [domain-driven-design-tactical](domain-driven-design-tactical.md), [anti-patterns-and-big-ball-of-mud](anti-patterns-and-big-ball-of-mud.md)

## Sources
- Clean Architecture: A Craftsman's Guide to Software Structure and Design, Robert C. Martin (2017)
- Clean Code: A Handbook of Agile Software Craftsmanship, Robert C. Martin (2008)

_Created using Anthropic Claude._
