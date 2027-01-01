# Design Patterns (Gang of Four)
A shared vocabulary of proven solutions to recurring object-oriented design problems, useful as a name both sides of a conversation already understand — not a checklist to work through on every class.

## Key ideas
- The Gang of Four (Gamma, Helm, Johnson, Vlissides) organized object-oriented patterns into three categories: creational (how objects get created — Factory Method, Abstract Factory, Builder, Singleton, Prototype), structural (how objects are composed into larger structures — Adapter, Decorator, Composite, Proxy, Facade, Bridge), and behavioral (how objects communicate and share responsibility — Strategy, Observer, Command, Template Method, Iterator, State, Chain of Responsibility).
- The real value of a pattern name is as compression: saying "this is a Strategy" tells another engineer the shape of the solution (an interchangeable algorithm behind a common interface) in one word, instead of a paragraph of explanation.
- Patterns describe a problem/solution pair found to recur in practice; they are not a target to hit. A codebase with zero named patterns and one with twenty are both potentially well-designed or badly designed — the patterns are a side effect of solving real problems well, not the goal.
- Several patterns exist specifically to decouple a varying piece of behavior from the code that uses it: Strategy swaps out an algorithm at runtime; Decorator adds behavior around an object without changing its class; Observer lets objects react to another object's state changes without tight coupling; Adapter lets incompatible interfaces work together; Factory defers the decision of exactly which concrete class to instantiate; Command turns a request into an object so it can be queued, logged, or undone.
- Many patterns exist to work around limitations of statically-typed, class-based languages circa the early 1990s. Languages with first-class functions, closures, or built-in generics often achieve the same outcome with far less ceremony (a Strategy is frequently just a function parameter; a Command is often just a closure).
- "Pattern-itis" (also called over-engineering via patterns) is the failure mode of reaching for a named pattern, and its associated extra classes and indirection, where a plain function or a simple conditional would solve the actual problem — the pattern's ceremony cost exceeds the flexibility it buys.

## How to apply
1. Let the need for flexibility (multiple interchangeable implementations, runtime-selected behavior, decoupling two things that must vary independently) come first, then reach for the pattern that matches that need.
2. Use pattern names as communication shorthand in code review and design discussion ("let's make this a Strategy") rather than silently applying patterns and leaving reviewers to reverse-engineer intent.
3. Before applying a pattern, check whether your language already gives you the same capability more directly (a higher-order function instead of Strategy, a built-in iterator instead of hand-rolling Iterator).
4. Introduce a pattern when you hit the second or third variation of the same behavior, not preemptively for a single current case ("you aren't gonna need it" applies to pattern scaffolding too).
5. When reviewing code that uses a named pattern, verify the problem it solves is actually present — a Factory with exactly one concrete product, or a Strategy with exactly one implementation, is usually unnecessary indirection.

## Watch out for
- Adding a pattern's full class structure (interface + concrete classes + factory) for a case with only one implementation and no planned second one.
- Mistaking "uses design patterns" for "well designed" — patterns are a vocabulary for solutions, not a proxy for quality.
- Forcing a textbook pattern's exact shape onto a problem that's almost, but not quite, the canonical case, producing an awkward fit instead of adapting the idea.

## Related
[clean-architecture](clean-architecture.md), [hexagonal-ports-and-adapters](hexagonal-ports-and-adapters.md)

## Sources
- Design Patterns: Elements of Reusable Object-Oriented Software, Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides (1994)

_Created using Anthropic Claude._
