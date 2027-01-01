# Modern practice

**Nothing in this file is a rule from the Google guide.** Versions checked on 2026-12-24 from
`static.rust-lang.org`, `RELEASES.md` and crates.io. Nothing here was compiled or run: no Rust
toolchain was available.

## Contents

Versions · Official style · Language changes · Lints · Guide errors and tensions · CI

## Versions

| Component | Version |
|---|---|
| Rust stable | 1.101.0 |
| rustfmt | 1.12.0 |
| Newest stable edition | 2024 (since 1.85) |
| cargo-nextest / cargo-deny / cargo-audit | 0.9.154 / 0.22.3 / 0.23.0 |
| cargo-semver-checks / cargo-llvm-cov | 0.52.0 / 0.9.4 |

## Official style (rustfmt applies much of this by default, not all)

4-space indent, 100 columns (comment-only lines 80), block indent, trailing commas in multi-line
lists, one `derive` attribute, `//` over `/* */`, doc comments before attributes, version-sorted
imports. `Cargo.toml`: `[package]` first with `name`, `version`, then other keys, `description`
last; keys in other sections are version-sorted.

## rustfmt option stability (as shipped with 1.101.0)

| Option | Stable | Note |
|---|---|---|
| `max_width` | yes | 100 is already the default |
| `hex_literal_case` | yes | Default `Preserve` |
| `format_macro_matchers` | no | Nightly only |
| `imports_granularity` | no | Nightly only, though the guide's import rule maps to it |
| `group_imports` | no | Nightly only |

So on stable, one-module-per-`use` must be checked in review.

## Language and library changes worth applying

| Since | Change | Effect on review |
|---|---|---|
| 1.65 | `let ... else` | Early return without `unwrap` |
| 1.74 | `[lints]` table in `Cargo.toml` | Keep lint levels in the manifest |
| 1.75 | `async fn` in traits | `async-trait` often unnecessary; not dyn compatible, and public traits need thought about `Send` |
| 1.77 | `Mutex::clear_poison` | Exists, but the guide's poison rule still says not to reach in |
| 1.80 | `LazyLock`, `LazyCell` | Lazy statics without code before `main` |
| 1.81 | `#[expect(lint)]` | Prefer to `allow`: warns once the exception is stale |
| 1.85 | Edition 2024, async closures | `unsafe extern`, unsafe attributes such as `#[unsafe(no_mangle)]`, `unsafe_op_in_unsafe_fn` warns, `env::set_var` is unsafe |
| 1.88 | Let chains (edition 2024) | `if let ... && let ...` |

## Clippy lints that back guide rules

| Rule | Lint (group) |
|---|---|
| Borrow the data | `borrowed_box` (complexity), `ptr_arg` (style) |
| Conversion naming | `wrong_self_convention` (style) |
| Standard traits, `Default` | `should_implement_trait`, `new_without_default` (style) |
| `len` with `is_empty` | `len_without_is_empty` (style) |
| Glob imports | `wildcard_imports`, `enum_glob_use` (pedantic) |
| `non_exhaustive` | `exhaustive_enums`, `exhaustive_structs` (restriction) |
| `// SAFETY:` / `# Safety` | `undocumented_unsafe_blocks` (restriction), `missing_safety_doc` (style) |
| Panic docs | `missing_panics_doc` (pedantic) |
| `expect` over `unwrap` | `unwrap_used` (restriction) |
| Listing variants | `wildcard_enum_match_arm` (restriction) |
| `must_use`, `for_each`, bool params | `must_use_candidate`, `needless_for_each`, `fn_params_excessive_bools` (pedantic) |
| Lock across `.await` (not a guide rule) | `await_holding_lock` (suspicious) |

Restriction lints are opt-in one at a time; never enable the whole group. `-D warnings` belongs
in CI, not in source, so a new toolchain does not break builds for users.

## Guide errors and tensions

- **`from_str` signature.** The guide writes the method as `fn from_str(&str) -> Self`;
  `FromStr::from_str` returns `Result<Self, Self::Err>`. An infallible constructor wants
  `From<&str>` instead.
- **`catch_unwind`.** The error section mentions it as possible coarse recovery; the
  implementation section bans it in first-party code. Follow the ban.
- **Old or loose examples.** `extern crate` is unnecessary since edition 2018. The
  `mem::transmute` import example omits the `unsafe` the call needs.
- **`hex_literal_case`** is now stable, so the stable-toolchain caveat no longer applies to it.
- **`Copy` errors** and **`PartialEq` over `Eq`:** adding a `String` field later removes `Copy`,
  a breaking change; Clippy's `derive_partial_eq_without_eq` (nursery) advises the opposite for
  `Eq`. Follow the guide, but judge public types with stability in mind.
- **Versus the API Guidelines:** their naming table lists `new` or `with_more_details`
  constructors (compare `Vec::with_capacity`), and their constructor section suggests a
  `_with_foo` suffix. The guide says `new_with_foo` and gives `with_foo` to closure accessors, so
  follow the guide.
- The official style guide's editions page still calls edition 2024 nightly-only; it is stable.

## Errors in real code (outside the guide)

The guide does not cover error libraries. A common convention is `thiserror` (2.0.24) for typed
library errors and `anyhow` (1.0.105) in application top levels. Implement
`std::error::Error` (also in `core` since 1.81), keep messages lowercase without a trailing
period, and do not expose a dependency's error type in a public API by accident.

For async application code outside Chromium, `tokio` (1.55.0) is the usual runtime: do not block
in async tasks or hold a `std` lock across `.await`.

## CI (commands from memory, not run)

```sh
cargo fmt --all --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test --all-features
RUSTDOCFLAGS="-D warnings" cargo doc --no-deps
cargo deny check            # advisories, licences, sources
cargo semver-checks         # libraries: accidental breaking changes
```

Pin the toolchain in `rust-toolchain.toml` and commit `Cargo.lock` for reproducible builds.

_Created using Anthropic Claude._
