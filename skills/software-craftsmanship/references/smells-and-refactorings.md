# Code smells and the refactorings that fix them

A smell is a hint, not a verdict. Name it, check that it really costs
something here, then apply the smallest safe refactoring with the tests
green. Names follow Martin Fowler's *Refactoring* catalogue so reviews share
a vocabulary.

## Smells

| Smell | Looks like | Usual refactoring |
|---|---|---|
| Long function | Scrolling to understand one function; comments that act as section headings | Extract Function; Replace Temp with Query |
| Large module or struct | Many fields used by disjoint groups of methods | Extract Class/Type; Move Function |
| Long parameter list | Five or more parameters; the same group passed everywhere | Introduce Parameter Object; Preserve Whole Object |
| Flag argument | `doThing(x, true)` | Split into two named functions |
| Duplicated knowledge | One rule encoded in two places that must change together | Extract Function; Pull Up into a shared helper |
| Divergent change | One module edited for unrelated reasons | Split by responsibility (SRP) |
| Shotgun surgery | One change edits many modules | Move Function/Field to gather the concern (CCP) |
| Feature envy | A function uses another type's data more than its own | Move Function to where the data lives |
| Data clumps | The same three values always travel together | Introduce a value type |
| Primitive obsession | Strings and ints for money, IDs, durations or states | Replace Primitive with a domain type; enums |
| Repeated switch on type | The same `switch kind` in several places | Replace Conditional with Polymorphism, or a map of handlers |
| Speculative generality | Interfaces with one implementation and no test use; unused options and hooks | Inline; Collapse Hierarchy; delete |
| Message chains | `a.B().C().D()` | Hide Delegate; ask, don't reach |
| Middle man | A type that only forwards calls | Remove Middle Man; Inline |
| Global or mutable shared state | Package-level variables written at runtime; singletons | Inject the dependency; make it immutable |
| Comments as deodorant | A comment explaining confusing code | Rename; Extract Function with an intention-revealing name |
| Dead code | Unreachable branches, unused exports, commented-out blocks | Delete (version control keeps it) |
| Framework in the domain | Business rules importing HTTP, ORM or SDK types | Introduce a port (interface) owned by the domain; adapter implements it |
| Dependency cycle | Package A imports B, and B imports A (directly or through others) | Dependency Inversion; extract the shared part into a third package |

## Safe refactoring steps

- Have tests covering the behaviour first. If there are none, add
  characterisation tests that pin the current output, odd behaviour included.
- Take one small, named step at a time, run the tests after each, and commit
  often. Use the IDE's or language server's automated refactorings (rename,
  extract, move) where you can; they don't mistype.
- Separate refactoring commits from behaviour-change commits so each is easy
  to review and revert.
- For a large change, use parallel change (expand, migrate callers,
  contract) or a strangler around the old code, never a big-bang rewrite.
- Stop when the code is clear enough for the change at hand. Refactoring
  serves the next feature, not perfection.

## Writing it up in a review

`<smell> in <file:line>: <why it costs here>. Suggest <refactoring>: <one
concrete sentence or snippet>.` Separate must-fix (correctness, security,
broken contracts) from suggestions (smells), and say which is which.

_Created using Anthropic Claude._
