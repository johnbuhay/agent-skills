# Wiki Craft Index

## Foundations

- [craftsmanship-manifesto](references/craftsmanship-manifesto.md): Writing code that works is the entry fee, not the goal; the craftsmanship movement asks for well-made software, built by people who keep getting better at the trade, together.
- [simple-design](references/simple-design.md): Kent Beck's four rules give simplicity a testable definition and a strict priority order, so "simple" stops being a matter of taste.
- [technical-debt](references/technical-debt.md): Shortcuts in design or implementation behave like financial debt: they buy speed now and charge interest, in extra effort, on every change that touches them afterward, until someone pays down the principal.
- [dry-yagni-and-composition](references/dry-yagni-and-composition.md): A family of small, independent rules of thumb that all push toward the same outcome: fewer places where one piece of knowledge or one dependency can go stale.

## Design principles and components

- [solid-principles](references/solid-principles.md): Five principles, named by Robert C. Martin, for arranging classes and modules so that change in one place doesn't force change everywhere else.
- [component-cohesion](references/component-cohesion.md): Three principles for deciding which classes belong in the same deployable component together — and why that decision is never really finished.
- [component-coupling](references/component-coupling.md): Three principles for how components should depend on each other, plus a pair of metrics that turn "this component feels wrong" into something you can actually measure and plot.

## Architecture

- [clean-architecture](references/clean-architecture.md): Keep source-code dependencies pointing inward toward business rules, so frameworks, databases and UI become replaceable details instead of the foundation everything else is built on.
- [hexagonal-ports-and-adapters](references/hexagonal-ports-and-adapters.md): Wrap the application core in a ring of interfaces ("ports") so every technology it talks to plugs in through a replaceable "adapter" on the outside.
- [domain-driven-design-strategic](references/domain-driven-design-strategic.md): Draw explicit boundaries around each part of the business domain where a word means one consistent thing, and manage the relationships between those boundaries deliberately.
- [domain-driven-design-tactical](references/domain-driven-design-tactical.md): Give each kind of domain object a name that matches how it actually behaves — entity, value, aggregate, event, or service — so the code reads like the domain.
- [design-patterns-overview](references/design-patterns-overview.md): A shared vocabulary of proven solutions to recurring object-oriented design problems — a name both sides of a conversation already understand, not a checklist.
- [architecture-decision-records](references/architecture-decision-records.md): Write down the "why" behind a hard-to-reverse decision at the moment you make it, in a short fixed format, so the reasoning survives the code around it.
- [anti-patterns-and-big-ball-of-mud](references/anti-patterns-and-big-ball-of-mud.md): The most common architecture found in real systems is no architecture at all, and it usually gets there through a series of individually reasonable shortcuts.

## Testing and refactoring

- [test-driven-development](references/test-driven-development.md): Write a failing test before the code that satisfies it, then let the discomfort of a red test drive both the design and the implementation.
- [test-doubles](references/test-doubles.md): A vocabulary of five distinct stand-ins for a real dependency, each trading realism for control in a different way.
- [test-pyramid-and-strategy](references/test-pyramid-and-strategy.md): Shape your test suite like a pyramid — many fast unit tests, fewer integration tests, a thin layer of end-to-end tests — or pay for it in slow, flaky feedback.
- [property-based-and-mutation-testing](references/property-based-and-mutation-testing.md): Two techniques that test the tests: generate inputs instead of hand-picking them, and inject bugs instead of waiting for real ones.
- [legacy-code-and-characterization-tests](references/legacy-code-and-characterization-tests.md): Legacy code is simply code without tests, and the safe way in is to pin down what it currently does before changing what it should do.
- [refactoring-discipline](references/refactoring-discipline.md): Refactoring changes a program's internal structure without changing what it observably does, and it only stays safe apart from adding behavior.
- [contract-and-consumer-driven-testing](references/contract-and-consumer-driven-testing.md): Let the consumer of an integration write down what it expects and the provider verify against it, catching cross-service breakage without a full end-to-end run.

## Process and delivery

- [pair-and-mob-programming](references/pair-and-mob-programming.md): Two or more people working on the same code at the same time trade some raw typing speed for continuous review, shared context and faster learning.
- [trunk-based-development-and-ci](references/trunk-based-development-and-ci.md): Keeping everyone's changes merging into one shared line at least daily, in small pieces, so integration stays cheap.
- [continuous-delivery-and-feature-flags](references/continuous-delivery-and-feature-flags.md): Keeping the codebase releasable at all times, and using flags to decide separately when code ships and when a feature goes live.
- [code-review-practice](references/code-review-practice.md): A second set of eyes is excellent at catching design and intent problems, and a poor substitute for the automated tests that should catch line-level bugs.
- [estimation-and-agile-practices](references/estimation-and-agile-practices.md): Estimating software is structurally harder than estimating most other work; good practice treats an estimate as a planning input, not a promise.
- [definition-of-done-and-quality-gates](references/definition-of-done-and-quality-gates.md): An explicit, team-agreed bar for what "finished" means removes the single most common source of quiet disagreement on a team.
- [dora-metrics-and-measuring-quality](references/dora-metrics-and-measuring-quality.md): Four outcome metrics from the DORA research program measure how well a team actually delivers software, instead of how busy it looks.
