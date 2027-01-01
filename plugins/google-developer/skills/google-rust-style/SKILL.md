---
name: google-rust-style
description: Write, review and refactor Rust to Google's Rust Style Guide (API design, ownership, errors, naming, docs, unsafe) with current tooling (rustfmt, Clippy, cargo). Use whenever the user asks to write, design, review, refactor, document, lint or format Rust code, a crate or a library API, to choose between Option, Result and panic, to name methods or types, or to set up Rust linting and CI, even if they do not mention Google or a style guide.
license: CC-BY-3.0
metadata:
  short_description: Write and review Rust in Google's style, with current tooling.
  license_url: https://creativecommons.org/licenses/by/3.0/
  category: Development
---

<!--
Copyright (c) 2026 John Buhay
This work is licensed under the Creative Commons Attribution 3.0 Unported License.
To view a copy of this license, visit https://creativecommons.org/licenses/by/3.0/
-->

# Google Rust style

Rules from the [Google Rust Style Guide](https://google.github.io/styleguide/rustguide.html), plus
current language and tooling notes the guide does not cover. The two are kept apart so that a
review can say which is which.

## Which rule wins

1. The project's own conventions and tooling configuration.
2. This guide. Items marked [chrome] or [Fuchsia] bind only that codebase.
3. The official [Rust Style Guide](https://doc.rust-lang.org/style-guide/) and
   [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/), where they do not conflict
   with this guide.

For design principles and TDD, load **software-craftsmanship** too; this skill holds only the
Rust-specific rules.

## Library or application

Decide this first. API design rules are **binding for library code** (used by other projects) and
**strong recommendations for application code**, where simplicity and directness come first and
premature generalization is to be avoided.

## Core rules

- Format with the codebase's formatter; `#[rustfmt::skip]` only for deliberate alignment or
  generated code.
- No glob imports (narrow exceptions); one module per `use`; import types, call free functions as
  `module::function()`.
- Avoid `Rc`/`Arc` and `.clone()` used to dodge the borrow checker.
- Take `&T`, `&[T]`, `&str`, `Option<&T>`, not references to containers.
- `Option` for an obvious failure, `Result` when the caller needs the reason, `panic!` for bugs.
- Newtype over alias where meaning or safety differs; named fields over tuples.
- Implement standard traits instead of look-alike methods; derive where possible.
- Constructors `new`, `new_with_foo`, `try_new`, `from_foo`; getters have no `get_` prefix.
- Document public APIs, panic cases and `unsafe` contracts.
- No `unsafe` unless safe code cannot do it; every `unsafe` block gets a `// SAFETY:` comment.
- No unstable features (narrow per-codebase exceptions), no code before `main()`, no
  `panic::catch_unwind` in first-party code.
- Public enums, and structs with public fields, used by other teams get `#[non_exhaustive]` unless
  a guide exception applies.
- Pattern match instead of check-then-`unwrap`; `expect` over `unwrap`.

## How to work

**Writing:** establish library or application, edition and existing lint settings. Write the
public API and its doc comments first, then tests, then code.

**Reviewing:** report bugs and soundness problems first, then guide departures, then preferences.
For each, give the line, the rule (and whether it is binding here), and the fix. Label anything
from `modern-practice.md` as not from the guide.

**Editing:** follow the file's conventions. Do not reformat or restyle code you have no other
reason to change; offer that separately. Do not add `#[non_exhaustive]` or change signatures of a
published API without saying it breaks callers.

**Finish by running** `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`,
`cargo test` and, for documented libraries, `cargo doc --no-deps`, or the project's equivalents.
Say which you could not run.

## References

| File | Read it when |
|---|---|
| [references/code-organization.md](references/code-organization.md) | Scope, crates, modules, imports, formatting |
| [references/api-design.md](references/api-design.md) | Ownership, signatures, errors, types, traits, macros |
| [references/naming-and-docs.md](references/naming-and-docs.md) | Names, doc comments, `unsafe`, accessors, attributes |
| [references/implementation.md](references/implementation.md) | Concurrency, matching, assertions, iterators, tests |
| [references/modern-practice.md](references/modern-practice.md) | **Not from Google.** Current versions, lints, guide errors |
| [assets/rustfmt.toml](assets/rustfmt.toml), [assets/lints.toml](assets/lints.toml) | Adding format and lint settings (untested) |

## Source and license

Adapted from the Google Rust Style Guide, © Google, licensed
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); its code samples are licensed
[Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Rules are restated and condensed,
examples are shortened or rewritten, and material not in the guide is added in
`modern-practice.md` and `assets/`. Google does not endorse this skill. Guide text as fetched on
2026-12-24.

_Created using Anthropic Claude._
