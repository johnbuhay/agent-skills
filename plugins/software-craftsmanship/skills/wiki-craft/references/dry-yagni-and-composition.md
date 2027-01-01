# DRY, YAGNI, KISS, Demeter, and Composition
A family of small, independent rules of thumb that all push toward the same outcome: fewer places where one piece of knowledge or one dependency can go stale.

## Key ideas
- DRY ("don't repeat yourself") is misread constantly as "don't repeat code." The actual claim is about knowledge: every piece of domain knowledge or business rule should have a single, authoritative place it's expressed. Two blocks of code can look textually identical and not violate DRY, if they represent two unrelated facts that merely happen to coincide today (accidental duplication); two blocks can look completely different and still violate it, if they both encode the same rule in different forms (true duplication) — the test is "if this rule changes, how many places do I have to remember to update?"
- Accidental duplication is safe to leave alone, and merging it is actively harmful: it creates a false coupling where two unrelated concerns are forced to change together just because someone once factored out their shared-looking code. The question to ask before deduplicating is "do these two things change for the same reason," not "do these two things look the same."
- YAGNI ("you aren't gonna need it") says: don't build the general mechanism, the config flag, or the extensibility hook for a need you're predicting, only for a need you have. The predicted need is often wrong in its details even when it's right in its existence, so the thing you build early is frequently the wrong shape and has to be reworked anyway — at which point you've paid for both the premature version and the correction.
- KISS ("keep it simple") is the broadest of these and the hardest to make concrete: prefer the solution with the least machinery that correctly solves the problem you actually have, resisting the pull toward clever or general solutions that impress but don't serve the current requirement better.
- The Law of Demeter ("only talk to your immediate friends") says a method should only call methods on: itself, its own fields, its parameters, objects it creates, and objects held by the above — not reach through one object to grab a second object and call a method on that. A chain like `order.getCustomer().getAddress().getZipCode()` couples the calling code to the entire shape of `Customer` and `Address`, so any restructuring there breaks distant, unrelated callers; asking `order` for `getShippingZipCode()` directly keeps that knowledge local to `Order`.
- Composition over inheritance addresses the fragile base class problem: a subclass is tightly bound to the exact implementation details of its superclass, not just its documented contract, so a seemingly safe change to the base class (adding a call to a method the subclass also overrides, changing when a field is initialized) can silently break subclasses the base class author never even knew existed. Inheritance also only allows modeling one axis of variation at a time through a type hierarchy.
- "Favor has-a over is-a": instead of extending a base class to reuse its behavior, hold a reference to a collaborator object and delegate to it. This keeps the dependency explicit, swappable at runtime, and limited to the actual interface used, rather than the entire inherited surface. The strategy pattern is the classic instance: instead of subclassing a `Sorter` to change its comparison logic, `Sorter` holds a `Comparator` object and calls it — any comparison behavior can be plugged in without touching or subclassing `Sorter` at all.

## How to apply
1. Before merging two similar-looking pieces of code, ask whether they represent the same business rule or just a coincidental resemblance; merge only the former.
2. When you're tempted to add a parameter or branch for a future case with no current caller, write the concrete version instead and note the anticipated need, deferring the generalization until the rule of three triggers it.
3. When a method chains through two or more unrelated objects to reach a value or action, add a method on the nearest object that does what's actually needed, and have it reach through internally if it must.
4. When choosing between subclassing and composing, default to composition (hold a reference, delegate to an interface) unless you specifically need to override behavior across a stable, well-documented extension contract (and even then, keep the hierarchy shallow).
5. When reviewing a design for KISS, ask "what's the simplest thing that solves the actual stated problem" and treat any extra generality as something that must justify its own cost.

## Watch out for
- Chasing "no duplication" so hard that unrelated code gets merged behind a shared abstraction, creating coupling that's more expensive than the duplication it removed — this is the most common DRY misapplication.
- Using YAGNI as cover for not thinking about design at all; YAGNI defers concrete speculative features, it doesn't mean "never consider how this might need to change."
- Applying Demeter mechanically to the point of wrapping every collaborator in a forwarding method, which bloats classes with pass-through methods that add no real logic — the rule is about avoiding reaching through structure, not about banning all delegation to known collaborators.
- Treating "composition over inheritance" as "never use inheritance" — a shallow, well-documented hierarchy over a genuinely stable contract (e.g., a sealed set of shape types with no behavioral surprises) is fine; the warning is specifically about deep hierarchies and behavioral overriding.

## Related
[simple-design](simple-design.md), [solid-principles](solid-principles.md), [technical-debt](technical-debt.md)

## Sources
- The Pragmatic Programmer, Andrew Hunt and David Thomas (1999) — DRY, "only talk to your immediate friends" framing popularized alongside Demeter
- Refactoring, Martin Fowler (1999, 2nd ed. 2018)
- Design Patterns: Elements of Reusable Object-Oriented Software, Gamma, Helm, Johnson, Vlissides ("Gang of Four", 1994) — strategy pattern, "favor composition over inheritance"
- Extreme Programming Explained, Kent Beck (1999)

_Created using Anthropic Claude._
