# Hexagonal Architecture (Ports and Adapters)
Wrap the application core in a ring of interfaces ("ports") so every technology it talks to — a web server, a CLI, a database, a queue — plugs in through a replaceable "adapter" on the outside.

## Key ideas
- The hexagon shape is arbitrary; the point is there is no distinguished "front" or "back" of the application. Every external actor, whether it drives the application (a user, a test, a CLI) or is driven by it (a database, an email service), connects through the same kind of boundary: a port.
- A port is an interface owned by the application core and expressed in the core's own vocabulary, not in the vocabulary of the technology on the other side. An adapter translates between the external technology's shape and the port's shape.
- Driving (primary) adapters call into the application (a REST controller, a CLI parser, a test harness). Driven (secondary) adapters are called by the application (a repository implementation, an SMTP client). The core code never imports either kind directly — it depends only on the port interfaces.
- Symmetry is the key insight over a plain layered architecture: a test harness and a real UI are both just driving adapters plugged into the same port, which is what makes swapping a real database for an in-memory fake, or a real UI for an automated test, a one-line wiring change rather than a redesign.
- Because the core only sees interfaces, you can write and run its tests with no real infrastructure at all — fast, deterministic unit tests replace a large share of what would otherwise need integration tests against real systems.
- The architecture says nothing about internal layering of the core itself; it is specifically about the boundary between "the application" and "everything outside it," which is why it combines naturally with Clean Architecture's inward-pointing layers inside that boundary.

## How to apply
1. Write the port interfaces in the language of the domain (e.g., `OrderRepository.save(order)`), never in the language of the technology (not `executeQuery(sql)`).
2. Build the core against the ports only; do not let it import a database driver, an HTTP framework, or a message broker client.
3. Implement one adapter per technology per port, each as a thin translation layer with little or no business logic of its own.
4. For testing, write an in-memory or fake adapter for each driven port and wire it in place of the real one; this should require no change to the core.
5. When adding a new way to reach the application (a gRPC endpoint alongside the REST one, say), add a new driving adapter against the existing port rather than duplicating use-case logic.

## Watch out for
- Adapters that quietly carry business rules (a repository that also computes a discount) — that logic belongs in the core and now exists in two uncoordinated places.
- Ports so generic they just mirror a particular technology's API (a port with `query(sql)` is not a port, it's the database driver with extra steps).
- Over-applying the pattern to a small script or a single-purpose job where there is really only one adapter per port and will never be another; the indirection then buys nothing.

## Related
[clean-architecture](clean-architecture.md), [domain-driven-design-tactical](domain-driven-design-tactical.md)

## Sources
- Hexagonal Architecture, Alistair Cockburn (2005, article and later talks)
- Clean Architecture: A Craftsman's Guide to Software Structure and Design, Robert C. Martin (2017)

_Created using Anthropic Claude._
