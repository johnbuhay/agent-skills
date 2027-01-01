# Naming, documentation and other features

From the Google Rust Style Guide, restated.

## Contents

Naming · Accessors · Documentation · Unsafe and unstable · API stability · Attributes

## Naming

- **Methods** follow standard library style. `as_`, `to_`, `into_` must match the `self`
  convention.
- **Lifetimes** are descriptive, especially on types. Exceptions: very generic types like `Cow`;
  `'_` where it works; single letters that only relate a method's input to its output, or local
  higher-ranked `for<'a>` bounds (up to two; beyond that, strongly prefer names).
- **Generic parameters** are short and hint at their kind, ideally from the main bound. `T`/`U`
  are fine when nearly any type fits.
- **Extension traits** end in `Ext`.
- **Constructors:** `new`; `new_with_foo` if more than one; `try_new` if it returns `Result`.
  Value-to-value conversions: `from_foo` with a matching `From` impl.
- **Abbreviations:** none that people outside the project are unlikely to know, and never by
  dropping letters inside a word. Common ones (as on Wikipedia) and clear ones such as `IpAddr`
  are fine by reviewer judgment; still prefer not to.

## Accessors

| Name | Meaning |
|---|---|
| `foo()` | Returns `&T`, or `T` if `Copy` |
| `foo_mut()` | Returns `&mut T` |
| `take_foo()` | Resets the value and returns the old one |
| `set_foo(T)` | Sets by value |
| `replace_foo(T)` | Sets and returns the old value |
| `with_foo(f)`, `with_mut_foo(f)` | Access through a closure |

Closure accessors suit values behind `Mutex` or `RefCell` (they scope the guard without exposing
it) and changes that need follow-up or validation where `set_foo` cannot work (value costly or
impossible to clone). They often forward the closure's return value. Use `with_mut_foo` for the
mutable one when both exist; otherwise `with_foo` often mutates too.

## Documentation

- Document public APIs; the `missing_docs` lint helps.
- Give enough examples across the crate to show how it works; not every function needs one.
- Always document panics caused by malformed input, and the invariants of `unsafe` functions and
  traits.
- Lifetimes normally need no docs. When they encode a contract the signature does not show,
  explain it under `# Lifetimes`.
- Capitalize and punctuate. Do not explain the language ("implementation of trait X").
- Say something the code does not; otherwise omit it (allow the lint). Self-explanatory enum
  variants may go undocumented.
- `///` for items, `//!` at the top of a file for the module or crate, Markdown inside, official
  doc comment rules. `//` for implementation notes, TODOs and commented-out code. Mixing both is
  encouraged.
- Prefer hand-written doc comments to macro-generated ones.

```rust
/// Returns the first item called `name`, if any.
// TODO: example.com/12345 - take &str.
pub fn find_named(items: &[Item], name: String) -> Option<&Item> {
    todo!()
}
```

## Unsafe and unstable

- Write `unsafe` only if safe code cannot do the same. If you must:
  - wrap it in a safe abstraction away from business logic, ideally a separate crate with few
    dependencies beyond `std`;
  - add a `# Safety` doc section on unsafe abstractions saying how to use them soundly;
  - put a `// SAFETY:` comment on each `unsafe` block and impl saying why it is correct;
  - justify why there is no safe way, per block, file or target; if the reason is performance, say whether
    there are benchmarks.
- **No unstable features.** Exceptions: reviewed Android embedded needs; a small list Chrome style
  arbiters approve, normally with a path to stabilization; Fuchsia's own policy.

## API stability

- `len()` comes with `is_empty()`.
- Treat others' `#[doc(hidden)]` items as private.
- `pub const fn` only if it can stay `const`, or you will migrate users; removing `const` breaks.
- Overload operators only for their mathematical or logical meaning, not as shorthand.
- **`#[non_exhaustive]` enums** when public and used by other teams. Exceptions: the set cannot
  change (RGB, two states like a `bool`), or you commit to fixing breakage by LSC. Little-used
  enums may skip it.
- **`#[non_exhaustive]` structs** with public fields, same audience. Exceptions: fields unlikely
  to change (`Rectangle`); you will fix breakage by LSC; you want callers to use
  `..Default::default()` (which `non_exhaustive` forbids outside the crate).

## Attributes

- `#[must_use]` on functions whose return the caller cannot sensibly ignore (including pure
  functions) or that reports errors or critical information. Not needed if the return type is
  already `must_use`, as `Result` is.
- `#[must_use]` on types returned by such functions: error types, lazy computations.
- **Nothing runs before `main()`** (for example the `ctor` crate).

_Created using Anthropic Claude._
