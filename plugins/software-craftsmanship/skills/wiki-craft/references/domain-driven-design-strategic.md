# Domain-Driven Design: Strategic Patterns
Draw explicit boundaries around each part of the business domain where a word means one consistent thing, and manage the relationships between those boundaries deliberately rather than letting one tangled model cover everything.

## Key ideas
- Ubiquitous language: the team (engineers and domain experts together) agrees on a precise, shared vocabulary for the domain, and that vocabulary is used verbatim in conversation, documentation, and code (class names, method names) — not translated back and forth between "business speak" and "code speak."
- A bounded context is the boundary within which a model and its ubiquitous language hold a single, consistent meaning. The same word ("Account," "Order") can mean something different in another bounded context; that's expected and healthy, not a bug to be unified away.
- Most large systems need several bounded contexts, not one grand unified model. The strategic work is deciding where those boundaries fall — typically along the seams of the organization's own structure, subdomains, or team ownership.
- Context mapping names the relationship between two bounded contexts so the integration is a deliberate choice, not an accident: partnership (two teams coordinate as equals), shared kernel (a small deliberately shared subset of model and code), customer-supplier (upstream team serves downstream team's needs), conformist (downstream just accepts upstream's model as-is), anticorruption layer (downstream translates upstream's model at the boundary so upstream's concepts don't leak in), and open host service (upstream publishes a stable protocol for many consumers).
- An anticorruption layer is the standard defense when integrating with a legacy system, a vendor, or any upstream you don't trust to keep a clean model — it costs translation code but prevents that system's quirks from infecting your own domain model.
- Core domain vs. supporting/generic subdomain: not every part of the system deserves the same design investment. Identify the part that is actually the source of competitive differentiation and spend the deepest modeling effort there; generic subdomains (e.g., authentication) can often be bought or handled simply.

## How to apply
1. Before modeling, get domain experts and engineers to agree on terms out loud, and write those terms down as the ubiquitous language for that context.
2. Look for places the same word is being used with two different meanings by two different groups — that's a sign a bounded context boundary belongs there.
3. For each integration between contexts, name the relationship explicitly (one of the context-mapping patterns) rather than leaving it as an unexamined API call.
4. When integrating with a system you don't control the model of, default to an anticorruption layer rather than letting its types spread through your codebase.
5. Identify your core domain and intentionally spend less design effort on generic subdomains; this is a resourcing decision, not just a technical one.

## Watch out for
- Drawing bounded contexts along technical lines (one per microservice, one per database) instead of along where the meaning of terms actually changes — the two don't always line up.
- Skipping the anticorruption layer "for now" when integrating a messy legacy system, then discovering its model has quietly become your model.
- Treating "ubiquitous language" as a glossary document that's written once and ignored, rather than language actually used in code and conversation.

## Related
[domain-driven-design-tactical](domain-driven-design-tactical.md), [hexagonal-ports-and-adapters](hexagonal-ports-and-adapters.md), [anti-patterns-and-big-ball-of-mud](anti-patterns-and-big-ball-of-mud.md)

## Sources
- Domain-Driven Design: Tackling Complexity in the Heart of Software, Eric Evans (2003)
- Implementing Domain-Driven Design, Vaughn Vernon (2013)

_Created using Anthropic Claude._
