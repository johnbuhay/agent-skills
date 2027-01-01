# Concurrency, implementation and testing

From the Google Rust Style Guide, restated.

## Contents

Concurrency · Types and matching · Panics and assertions · Iterators and strings · Tests

## Concurrency

- **Never reach inside a poisoned mutex**, whatever the reason.
- [chrome] No `async`/`.await`. Prefer sequences to threads; do not start threads through `std`.
- [Fuchsia] Use `fuchsia_sync::Mutex`, not `std::sync` or `parking_lot`.

## Types and matching

- Annotate enough that someone who knows the codebase can tell inferred types, especially for
  generic returns (`.into()`, `.parse()`) and complex chains. Prefer annotating the binding to
  turbofish; in a forced turbofish, `_` is generally fine.
- Prefer matching to check-then-unwrap: `if let Some(v) = option`, not `is_some()` then
  `unwrap()`.
- On `non_exhaustive` enums, prefer naming every variant, including ones you ignore
  (`Shape::Triangle | _ => {}`). If you care about specific ones only, use `if let` or
  `let ... else`; a `match` with `_` is fine when clearer.

## Panics and assertions

- When an invariant cannot be in the types and a panic is needed, use `expect` with the reason.
- Add `assert!` messages where useful, especially instead of a comment, when users will see it,
  when a value helps diagnosis, or to say whether the caller misused the API or the code is wrong.
  Do not just restate the condition.
  `assert!(refund > 0, "refund must be positive, got {refund:?}");`
- **`panic::catch_unwind` is banned** in first-party code: it needs `panic=unwind`, and Chrome,
  Android and Fuchsia require `panic=abort`.

## Iterators and strings

- Avoid long or complex combinator chains, especially ones that branch or mutate outside state;
  write a loop.
- Do not build a chain in a `for` header; name it in a variable first.
- Avoid `for_each` without a good reason.
- Short chains, or ones whose combinator carries real logic (`any`), are preferred to a loop.
- Use `format!`/`write!` to join more than two strings or to substitute into a literal, rather
  than `+` or `str::replace`: fewer allocations and no home-made templates.

## Tests

Use the codebase's test framework, which is often not plain `#[test]`: Chrome uses
`rust_gtest_interop` (runs inside C++ test binaries); Fuchsia uses `#[fuchsia::test]`.

_Created using Anthropic Claude._
