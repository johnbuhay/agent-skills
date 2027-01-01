# Scope, organization and formatting

From the Google Rust Style Guide, restated.

## Contents

Scope and goals · Public Rust rules · Library and application code · Crates and modules ·
Imports · Formatting

## Scope and goals

- "Style" covers formatting and also API and implementation design. The aim is consistent Rust
  across Google (google3, Android, ChromeOS, Fuchsia, Chrome). Android, Chromium and other
  codebases intend to start applying it and may set their own strictness.
- Rules aim to: favor reading and maintenance over writing; favor automation and large-scale
  changes (LSCs); match the wider Rust ecosystem; justify their cost; and settle minor disputes
  (rules that do only this are kept few).

## Public Rust rules

Follow the official Rust Style Guide (mostly enforced by rustfmt) and the Rust API Guidelines
wherever they do not conflict with this guide. A conflict means this guide suggests something the
official style guide discourages or ranks below its main pattern.

## Library and application code

| Kind | Meaning | API design rules |
|---|---|---|
| Library | Used by other projects; solves a general problem | Binding |
| Application | Used by one application; solves a specific problem | Strong recommendation; prefer simplicity, avoid premature abstraction |

## Crates and modules

A crate is the unit of compilation and always has a nameless root module. Modules control
visibility and can split code across files.

- **Prefer small crates** [chrome], ideally one file around one abstraction. Split when you can.
  One crate is one `rust_static_library` rule. The root may re-export public APIs from leaf
  submodules. First decide whether APIs belong in the same crate, then whether submodules help.
  Larger crates are allowed when trait coherence forces types and traits together, or for a large
  foundational library. Why: smaller build targets, better parallelism and caching.
- **Flat file layout** [chrome]: a `rust_library`'s `.rs` files sit in one directory, without
  subdirectories. Wanting them means the crate is too big. Exception: `//third_party` code also
  built with Cargo uses the normal Cargo layout.
- **Name a file and leaf module after its main item** (`Foo` in `foo.rs`). Modules with no main
  abstraction may be named freely.
- **No API implementation in non-leaf modules**: only module declarations (not definitions) and
  re-exports. Leaf modules may still contain `mod test` and bridge modules such as
  `#[cxx::bridge]`. A little code that ties things together may be fine.

## Imports

- **No glob imports**, except optionally: `use super::*` in inline modules; `use Enum::*` inside
  the enum's methods or functions mainly about it; `pub use submodule::*` in non-leaf modules; and
  C++ interop merging of one namespace from several crates into a module that is not public.
  A third-party prelude is the reviewer's call; avoid defining preludes.
- **One module per `use`** (rustfmt `imports_granularity = "Module"`): no `::` inside braces.
  `use foo::bar::{Bar, Baz};`, not `use foo::{Foo, bar::Bar};`.
- **Prefer importing traits locally**, in the function body, unless used widely in the file.
- **Call free functions through their module**: `mem::transmute(y)`, not an imported
  `transmute(y)`. Exceptions: clearly distinct names (typically C++ functions); in Chromium, small
  single-purpose first-party crates; module names likely to collide.
- **Use type and trait names unqualified** (`Regex`, with a `use`). Exceptions: ambiguity
  (`io::Error`, or rename to `IoError`); large groups of types such as rustc's `hir`; macros and
  generated code; very many dependencies where imports would swell for little gain.
- [chrome] Import with `chromium::import!`.

## Formatting

- Use the codebase's formatting tool (Chromium: `git cl format`).
- rustfmt settings the codebase may skip if it builds on stable and they are unavailable there:
  `max_width = 100`, `hex_literal_case = "Lower"` (`0xab12`), `format_macro_matchers = true`.
- Write invisible characters in literals as escapes, such as `\u{200D}`.
- `#[rustfmt::skip]` is allowed only for a specific alignment need (parallel lines, a matrix) or
  generated code (ideally use a `genrule`). Never for personal taste.

_Created using Anthropic Claude._
