---
name: software-craftsmanship
description: |-
  Language-neutral foundation for well-crafted software, drawn from the Manifesto for Software Craftsmanship and Robert C. Martin's Clean Code and Clean Architecture work: simple design, Red-Green-Refactor TDD, SOLID, component cohesion and coupling, code smells and safe refactoring. Use whenever the user asks to write, design, refactor, review or test code in any language, to enforce clean code standards, to untangle coupling or circular dependencies, to decide where code belongs, or says things like "clean this up", "make it maintainable", "write tests first", "is this good design?" or "review this PR", even if they do not name a principle. Language skills (go-development, python-development) build on this one; load both. For depth beyond this skill's short rules, the private `wiki-craft` wiki has 28 pages on architecture, testing strategy, DDD, patterns and process.
---

# Software craftsmanship

The foundation every language skill builds on. This skill says what good
looks like; `go-development` and `python-development` say how in each
language and win where idiom differs. Load the language skill too.

## What "well-crafted" means here

- **Working and verified:** behaviour is proven by automated tests, not by
  reading the code and hoping.
- **Easy to change:** the next requirement touches few places, and those
  places are obvious.
- **Honest:** no knowingly broken, insecure or brittle shortcut is shipped
  quietly. If a trade-off is made, it is stated in the code, the PR and the
  report to the user.
- **Left cleaner:** every module you touch ends up a little better (Boy
  Scout Rule), within the scope of the change. Don't expand a fix into a
  rewrite without asking.

## Simple design, in priority order

Kent Beck's four rules. When they conflict, the earlier rule wins.

1. **Passes the tests.**
2. **Reveals intention:** names and structure say what the code is for.
3. **No duplication of knowledge:** one place for each rule or fact. Similar-
   looking code that changes for different reasons is not duplication; leave
   it apart.
4. **Fewest elements:** no class, function, layer, interface or option
   without a present need (YAGNI). Abstractions are earned by a second use or
   a test seam, not anticipated.

## Workflow: Red, Green, Refactor

1. **Red:** write a failing test for the next small behaviour. Check that it
   fails for the reason you expect.
2. **Green:** write the simplest code that passes. Hard-coding is allowed
   for a moment; the next test removes it.
3. **Refactor:** remove duplication, improve names, extract functions, in
   small steps with the tests green after each. Never refactor and change
   behaviour in the same step.
4. **Repeat** until the acceptance criteria are covered, then run the full
   suite, the linters and the formatter.

- **Bugs:** first a test that reproduces the failure, then the fix (see
  `root-cause-debugging` for finding the cause).
- **Legacy code without tests:** add characterisation tests around the area
  you will change, find a seam (a parameter, an interface, a function value)
  to break the dependency, then change it.
- **Spikes:** throwaway exploration without tests is fine. Throw it away,
  then build the real thing test-first.

## Code-level rules

- **Names** reveal intent and the domain's language. A name that needs a
  comment is the wrong name. Small scopes get short names; wide scopes get
  descriptive ones.
- **Functions** do one thing at one level of abstraction. Few parameters; a
  boolean flag usually means two functions. No hidden side effects.
  Command-query separation: a function either changes state or answers a
  question.
- **Errors** are part of the design: fail fast at boundaries, carry context,
  handle each error once, never swallow one silently. Use the language's
  idiom (Go error values, Python exceptions).
- **Comments** explain why, a constraint, or a warning, never what the code
  says. Delete commented-out code.
- **Formatting** is the tool's job (gofmt, ruff format, prettier). Never argue
  about it by hand.
- **Boundaries:** wrap third-party APIs, frameworks and I/O behind code you
  own, so the domain does not change when they do.

## SOLID

| Principle | Rule | Smell when broken |
|---|---|---|
| Single Responsibility | One reason to change per module. Separate policy (business rules) from detail (I/O, formatting, persistence). | One change touches unrelated parts of a file; tests need a database to check arithmetic. |
| Open-Closed | Add behaviour with new code (a new implementation, a new function value), not by editing tested code. | The same `switch`/`if kind` is repeated in many places. |
| Liskov Substitution | Implementations honour the contract: same error semantics, no stronger preconditions, no surprising side effects. | Callers check the concrete type before calling. |
| Interface Segregation | Small, role-shaped interfaces owned by the client that uses them. | Fakes implement methods that panic with "not used". |
| Dependency Inversion | High-level policy depends on abstractions it owns; low-level detail implements them; wiring happens at the edge (`main`). | Business logic imports the HTTP framework, ORM or SDK. |

Apply SOLID to reduce the cost of change you can see, not to a speculative
future. A one-off script does not need a dependency-inverted architecture.

## Architecture: components and dependencies

**Cohesion: what goes together**

- **Common Closure (CCP):** group what changes together for the same reason.
  This is the main driver for an application.
- **Common Reuse (CRP):** don't force users of a package to depend on things
  they do not use. Split packages that are used apart.
- **Reuse/Release Equivalence (REP):** what is released together is versioned
  together. This matters for libraries and shared modules.

**Coupling: how packages depend on each other**

- **Acyclic Dependencies (ADP):** no cycles between packages. Break a cycle by
  inverting a dependency (the consumer owns the interface) or by extracting
  the shared piece.
- **Stable Dependencies (SDP):** depend towards stability. Volatile code (UI,
  handlers, adapters) depends on stable code (domain), never the reverse.
- **Stable Abstractions (SAP):** stable packages are abstract, so they can be
  extended without being edited.

**Layering:** domain at the centre with no framework imports, then use cases,
then adapters (HTTP, CLI, DB, cloud SDKs), with `main` wiring everything.
Organise by feature or domain (`billing/`, `orders/`), not by technical kind
(`models/`, `utils/`, `helpers/`).

## Going deeper (wiki-craft)

This skill is the short, load-every-time version. `wiki-craft` is the long version: a
private, interlinked wiki (28 pages) covering the Manifesto, simple design and technical
debt in depth; the five SOLID principles with their common misapplications; component
cohesion and coupling beyond the one-line table above; Clean/Hexagonal Architecture and
Domain-Driven Design (strategic and tactical); design patterns and architecture decision
records; TDD, test doubles, the test pyramid, property-based and mutation testing, legacy
code and characterization tests, contract testing; and process practice (pairing and
mobbing, trunk-based development, continuous delivery and feature flags, code review,
estimation, Definition of Done, DORA metrics). If the `wiki-craft` skill is installed, read its `index.md`,
then only the pages a question needs — do not preload the whole wiki.

Use it when: the user asks what a named concept means or where it comes from, a review
comment needs more than the one-line table above to land, a design decision has real
alternatives worth an ADR, or the task is architecture/testing-strategy work rather than a
single function's code.

## Reviewing and reporting

Before calling work done or approving a review, check:

- [ ] Tests describe the behaviour and edge cases, and fail without the
      change. The suite, linters and formatter all pass, and their output was
      read.
- [ ] Each function and module has one clear job. Names read as the domain.
- [ ] Business rules have no I/O, framework or SDK imports.
- [ ] Interfaces are small and owned by their caller. The dependency graph
      has no cycles.
- [ ] Errors are handled once, with context. No secrets in code, logs or
      tests.
- [ ] No speculative abstraction, dead code or commented-out code.
- [ ] Docs and the changelog or decision record are updated when behaviour
      or a decision changed.

Report results the way they are. Say which checks ran and which did not, and
quote any failure. Never present an unverified claim as done.

For review comments, use the `code-review` skill. Name the smell and propose
a specific refactoring from `references/smells-and-refactorings.md`.

## Reference files

| File | Read when |
|---|---|
| `references/smells-and-refactorings.md` | naming a problem in a review, or choosing the safe step that fixes it |
| `wiki-craft` skill, `index.md` (if installed) | a question needs more depth than this skill gives; see "Going deeper" above |

Language specifics: `go-development` (Go), `python-development` (Python
tooling in this workspace).

_Created using Anthropic Claude._
