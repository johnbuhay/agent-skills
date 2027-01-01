# SOLID Principles
Five principles, named by Robert C. Martin, for arranging classes and modules so that change in one place doesn't force change everywhere else.

## Key ideas
- **Single Responsibility Principle (SRP)**: a module should have only one reason to change — one axis of stakeholder/requirement that drives its content. Before/after: a `ReportGenerator` class that both computes report totals and formats them as HTML has two reasons to change (a calculation rule changes, or the finance team wants different formatting) and a change to one risks breaking the other; splitting it into a calculator and a separate HTML renderer means each has one stakeholder who can change it without touching the other.
- **Open/Closed Principle (OCP)**: a module should be open for extension but closed for modification — you should be able to add new behavior without editing code that already works and is already tested. Before/after: a `DiscountCalculator` with an `if/else` chain checking customer type (`if type == "gold" ... else if type == "silver" ...`) needs editing every time a new tier is added, risking the existing tiers; replacing it with a `DiscountPolicy` interface implemented per tier lets you add a new tier by adding a new class, leaving the calculator and existing policies untouched.
- **Liskov Substitution Principle (LSP)**: anywhere code expects a base type, a subtype must be substitutable without surprising it — a subtype has to honor the base type's behavioral contract, not just its method signatures. Before/after: a `Rectangle` base class with a `Square` subclass that overrides `setWidth` to also change height looks correct type-wise but breaks any code that sets width and height independently and expects area to update predictably; the fix is to not model Square as a Rectangle subtype at all, since "is a kind of" in the type system must match "behaves like" for callers.
- **Interface Segregation Principle (ISP)**: clients shouldn't be forced to depend on methods they don't use — a fat interface couples unrelated clients together through methods only some of them need. Before/after: a `Worker` interface with `work()` and `eat()` forces a `RobotWorker` implementation to provide a meaningless `eat()`; splitting into separate `Workable` and `Feedable` interfaces lets `RobotWorker` implement only `Workable`, and a change to `Feedable` no longer risks recompiling or retesting robot code.
- **Dependency Inversion Principle (DIP)**: high-level policy code should depend on abstractions, not on low-level implementation details — and, specifically, the abstraction should be owned by the high-level side. Before/after: an `OrderService` that directly constructs and calls a `MySQLOrderRepository` is locked to that specific storage technology and can't be tested without a real database; having `OrderService` depend on an `OrderRepository` interface it defines, with `MySQLOrderRepository` implementing it, lets you swap storage or substitute a test double without touching the service.
- The principles reinforce each other: DIP is largely what makes OCP achievable in practice. OCP says "extend without modifying," but that's only possible if the code that needs extending is written against an abstraction rather than a concrete class — which is exactly DIP's prescription. Without DIP, "open for extension" has no seam to extend through.
- SRP and ISP are the same idea applied at different grains: SRP is about a class having one reason to change; ISP is about an interface not forcing unrelated clients to share a reason to change. A class with too many responsibilities often forces a fat interface onto its clients, so fixing SRP upstream often fixes an ISP problem downstream for free.

## How to apply
1. When a class is hard to name without using "and" or "manager", that's a signal to look for an SRP split along its actual axes of change.
2. Before adding another branch to a conditional that dispatches on type, consider whether a polymorphic extension point (OCP) would let the next case be added without touching this one.
3. When you write a subclass, check whether it preserves the base type's preconditions, postconditions, and invariants, not just its method signatures — if callers of the base type would be surprised, it's an LSP violation even if it compiles.
4. When an implementation is forced to stub out or throw `NotImplementedError` for part of an interface, that's an ISP smell — split the interface along what clients actually use.
5. When a high-level module imports and directly instantiates a low-level one, check whether inverting that dependency (defining the interface on the high-level side) would let you test or swap the low-level detail independently.

## Watch out for
- Taking SRP to mean "one method per class" or "one class per file" — the "one reason to change" is about a cohesive axis of responsibility, not a literal method or line count; a class can rightly have several methods that all serve one responsibility.
- Introducing an interface for every class "just in case" to satisfy OCP or DIP before there's a second implementation or a testing need — this is premature abstraction, which YAGNI and the rule of three argue against; OCP is earned when a second variant actually shows up.
- Creating many tiny single-method interfaces in the name of ISP when the clients that use them always use the same group of methods together — segregate along real client usage patterns, not mechanically per method.
- Treating LSP violations as acceptable because "the types compile" — compiling is necessary but not sufficient; the behavioral contract is the actual requirement, and violating it produces bugs that only appear through polymorphic use.

## Related
[simple-design](simple-design.md), [dry-yagni-and-composition](dry-yagni-and-composition.md), [component-cohesion](component-cohesion.md), [component-coupling](component-coupling.md), [clean-architecture](clean-architecture.md)

## Sources
- Agile Software Development: Principles, Patterns, and Practices, Robert C. Martin (2002)
- Clean Architecture, Robert C. Martin (2017)
- Clean Code, Robert C. Martin (2008)

_Created using Anthropic Claude._
