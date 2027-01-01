# Style guide (canonical and normative)

The [Go Style Guide](https://google.github.io/styleguide/go/guide): the foundation. All Go code
is expected to follow it, and it outranks the other two documents.

## Contents

Principles in order · Clarity · Simplicity · Concision · Maintainability · Consistency ·
Core guidelines (formatting, MixedCaps, line length, naming, local consistency)

## Principles, in order of importance

1. Clarity
2. Simplicity
3. Concision
4. Maintainability
5. Consistency

When they pull apart, the earlier one wins.

## Clarity

The reader can tell what the code does and why. Judge it as the reader, not the author: ease of
reading beats ease of writing.

- **What:** if a reader may be unsure or needs prior knowledge, use more descriptive names, add
  commentary, break code up with whitespace and comments, or split into functions and methods.
- **Why:** names often carry it. Where they do not, comment, especially for a language nuance
  (a closure capturing a variable far from the loop), a business-logic nuance (actual user versus
  impersonator), an API that needs care, intricate performance code, or surprising type
  conversions in arithmetic.
- Commentary can also obscure: by restating the code, contradicting it, adding clutter or adding
  upkeep. Prefer self-describing names; comments usually explain why, not what.
- Keep code uniform, so that code which stands out signals something real (usually performance).

## Simplicity

Simple for the people who use, read and maintain it, in behaviour and in performance. Simple code:

- reads top to bottom;
- assumes neither prior knowledge nor memory of all preceding code;
- has no unnecessary abstraction;
- has no names that draw attention to something mundane;
- makes the flow of values and decisions clear;
- comments why rather than what, to stop future drift;
- has documentation that stands alone, useful errors and useful test failures;
- is often the opposite of clever code.

Simplicity of code and simplicity of API use can conflict. Either direction can be right: more
internal complexity so callers cannot misuse the API, or a little more work for callers so the
code stays understandable.

Add complexity deliberately, typically for performance or for several disparate customers. Then
document it, and add tests and examples, especially if there is both a simple and a complex way
to use it. Complexity is not forbidden; it should signal that care is needed. If code is very
complex for a simple purpose, revisit the implementation.

### Least mechanism

Among ways to express an idea, use the most standard tool that is sufficient:

1. a core language construct (channel, slice, map, loop, struct);
2. else the standard library (HTTP client, template engine);
3. else an existing core library (in the guide: Google's), before adding a dependency or writing
   your own.

It is easy to add machinery later and hard to remove it.

- A test that needs a different flag value sets the bound variable directly, not through
  `flag.Set`, unless the command-line interface itself is under test.
- For set membership a `map[string]bool` often suffices; use a set library only for operations a
  map makes impossible or very complicated.

## Concision

High signal to noise. Noise: repetition, extraneous syntax, opaque names, needless abstraction,
whitespace.

- Repetition hides the differences between near-identical blocks. Table-driven tests factor it
  out; what goes in the table decides how readable it is.
- Choose the structure that makes the important details most visible.
- Use common idioms. When code looks like a common idiom but differs, add signal:

```go
if err := doSomething(); err == nil { // if NO error
	// ...
}
```

## Maintainability

Code is edited far more often than written. Maintainable code:

- is easy to modify correctly, with APIs that can grow gracefully;
- states its assumptions, and uses abstractions that match the problem, not the code's shape;
- avoids unnecessary coupling and unused features;
- has a comprehensive test suite whose failures are clear and actionable.

**Abstractions cost.** Interfaces and types remove information from the point of use: tools jump
from a concrete type to its documentation, but only to the interface definition otherwise. The
maintainer may still need to know the implementation, which then has to be documented at the
interface or the call site. Use them when the benefit is sufficient.

**Do not hide critical details** in easy-to-miss places:

```go
// One character (= versus :=) changes the meaning.
if user, err = db.UserByID(userID); err != nil {
	// ...
}
// Clearer: declare, check, then assign.
u, err := db.UserByID(userID)
if err != nil {
	return fmt.Errorf("invalid origin user: %s", err)
}
user = u
```

- A lone `!` inside a long expression is easy to miss: name the parts (`leap4`, `leap100`,
  `leap400`) and comment the rule.
- A helper that hides critical logic or an edge case invites a future change that forgets it.

**Predictable names:** the same concept has the same parameter and receiver name, so that readers
can guess it and refactoring stays cheap.

**Few dependencies,** implicit and explicit. Do not depend on internal or undocumented behaviour.

**Think about evolution.** A slightly more complicated design can be worth it if later changes
become easier and safer.

## Consistency

Code that looks and behaves like similar code in the codebase, team, package and file.
Consistency overrides none of the other principles; it breaks ties. Package-level consistency is
usually the most immediately important, but it does not override documented style or global
consistency.

## Core guidelines

Expected of all Go code. They extend [Effective Go](https://go.dev/doc/effective_go) and rarely
change.

### Formatting

All source files match `gofmt` output. Generated code should generally be formatted too (for
example with `format.Source`), because people read it.

### MixedCaps

Multi-word names use `MixedCaps` or `mixedCaps`, never underscores, even against other languages'
habits: `MaxLength` exported, `maxLength` unexported, never `MAX_LENGTH`. Local variables count as
unexported. Exempt: generated protocol buffer APIs, and standard library operating system
interfaces such as `syscall` constants.

### Line length

There is no fixed limit. If a line feels too long, prefer refactoring to splitting. If it is as
short as practical, leave it long. Do not split a line:

- before an indentation change (function declaration, conditional);
- to break a long string, such as a URL, into pieces.

### Naming

More art than science. Go names tend to be shorter than elsewhere. A name should not feel
repetitive where it is used, should take its context into account, and should not repeat what is
already clear. Details are in [naming-and-commentary.md](naming-and-commentary.md).

### Local consistency

Where the guide says nothing, the author chooses, unless nearby code (file or package, sometimes
team or directory) is already consistent.

- Valid local choices: `%s` or `%v` for errors; buffered channels instead of mutexes.
- Not valid as local choices: line length limits; assertion-based test libraries.

If local style contradicts the guide but the effect stays within one file, raise it in review and
file a bug rather than fixing out of scope. Local consistency stops being a justification when a
change would worsen the deviation, spread it to more API surface or more files, or add a bug.
Then clean up in the same change, refactor first, or find a way that at least does not make it
worse.
