# Naming, comments and language

From the Google C++ Style Guide, restated.

## Contents

- [Choosing names](#choosing-names)
- [Naming table](#naming-table)
- [Comments](#comments)
- [TODO](#todo)
- [Inclusive language](#inclusive-language)

## Choosing names

- Names make purpose clear to a new reader outside the team; do not save width.
- Descriptiveness grows with scope. A header free function probably mentions its library; a local
  need not mention its function. `n`, `i`, `T` are fine in context.
- Avoid abbreviations unknown outside the project (Wikipedia is a rough test); never delete letters
  within a word. Capitalize an abbreviation as a word: `StartRpc`.
- Widely reused "vocabulary" names (like `absl::Status`) need documentation and extra design review.
- Naming rules are arbitrary but must be followed.

## Naming table

| Entity | Style | Notes |
|---|---|---|
| File | `my_useful_class.cc` | lowercase with `_` or `-`, follow project, else `_`; `.cc`, `.h`, `.inc`; `_test.cc` (`_unittest`, `_regtest` deprecated); specific; no names in `/usr/include` |
| Type, alias, enum, concept, type template parameter | `UrlTable` | no underscores |
| Variable, parameter, struct member | `table_name` | |
| Class data member (static too) | `table_name_` | static constants use constant style |
| Constant | `kDaysInAWeek`, `kAndroid8_0_0` | applies to `const`/`constexpr` of static storage (including template ones that differ by instantiation); optional for locals; not for values that differ per call |
| Function | `AddTableEntry()` | accessors may be `count()`, `set_count()`; function-like API constants too |
| Namespace | `my_project` | top-level names globally unique, one owner; nested ones avoid `std`, `absl` and other top-level names |
| Enumerator | `kOutOfMemory` | not macro style |
| Non-type template parameter | like a variable or constant | |
| Macro | `MYPROJECT_ROUND` | only if a macro is truly needed |
| Alias | as any new name, judged where defined | |

Names that mirror an existing C, C++ or Rust-interop entity may follow its convention (`bigopen()`,
`sparse_hash_map`, `LONGLONG_MAX`).

## Comments

- Vital, but good names come first. Write for the next maintainer. `//` or `/* */`, consistently;
  `//` is far more common.
- Files start with licence boilerplate. New files usually have no copyright or author line; consider
  removing an author line after large changes.
- A header declaring several user-facing abstractions has a comment describing the collection and
  what does not belong. Per-abstraction docs sit with the abstraction. A `.cc` without a header
  needs a file comment; a `.cc` or test beside a commented header does not.
- Every non-obvious class or struct says what it is for and how to use it, ideally with a short
  example, synchronization assumptions, and multithreading rules. Usage comments go with the
  interface, implementation comments with the implementation.
- Almost every function declaration has a comment (omit only for simple, obvious ones; private and
  `.cc` functions are not exempt). Start with a verb phrase ("Opens the file"). Say what and how to
  use it, not how it works:
  - inputs and outputs (backticked names help tooling);
  - whether it keeps references or pointers to arguments after the call;
  - which pointers may be null and what null does;
  - what happens to existing state of output or in/out arguments;
  - performance implications.
- Overrides: document what is specific, often nothing. Constructors and destructors: only
  non-obvious things such as ownership and cleanup.
- Definition comments explain anything tricky, why this approach, and lock reasoning; do not
  repeat the declaration.
- Class members: comment invariants, lifetimes and sentinels (`-1` or `nullptr` meaning) not clear
  from type and name.
- Every global variable says what it is, what for, and if unclear why it is global.
- Comment tricky implementation code. Do not restate what code does; say why, or make the code
  self-describing (`if (!IsAlreadyProcessed(element))`).
- Unclear call arguments, consider: named constant for a shared literal; enum instead of
  `bool`; options struct or class; named variables for complex expressions; as a last resort
  `/*completion_callback=*/nullptr`.
- Use proper punctuation, spelling and grammar. Short trailing comments may be less formal.

## TODO

- For temporary or good-enough code: `TODO` in capitals plus a bug, name, e-mail or link with the
  best context: `// TODO(bug 12345): remove this.` It is not a commitment by the named person.
- "At a future date" TODOs name a specific date or event.

## Inclusive language

- Avoid terms people may find offensive (`master`/`slave`, `blacklist`/`whitelist`, `redline`),
  even where neutral in intent. Use gender-neutral language except for a specific person; "it" for
  software.

_Created using Anthropic Claude._
