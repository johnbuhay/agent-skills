---
name: google-cpp-style
description: Write, review and refactor C++ to the Google C++ Style Guide, with current compiler and tool versions (clang-format, clang-tidy, cpplint). Use whenever the user asks to write, design, review, refactor, format or lint C++ code or headers, to choose between C++ constructs (ownership, errors, casts, auto, templates, lambdas, naming), or to set up C++ style tooling, even if they do not mention Google or a style guide.
license: CC-BY-3.0
metadata:
  short_description: Write and review C++ in Google's style, with current tooling.
  license_url: https://creativecommons.org/licenses/by/3.0/
  category: Development
---

<!--
Copyright (c) 2026 John Buhay
This work is licensed under the Creative Commons Attribution 3.0 Unported License.
To view a copy of this license, visit https://creativecommons.org/licenses/by/3.0/
-->

# Google C++ style

Rules from the [Google C++ Style Guide](https://google.github.io/styleguide/cppguide.html), plus
current versions and tooling the guide does not cover. The two are kept apart so that a review can
say which is which. There is no sibling C++ language skill; for design and testing principles load
`software-craftsmanship` as well.

## Which rule wins

1. The project's own conventions, and the style already in a file you are editing.
2. This guide.
3. Consistency, as a tie breaker only. It does not justify keeping an old style where a newer one
   is clearly better.

The guide optimizes for the reader, avoids surprising constructs, and reflects Google's codebase.
Some rules (no exceptions, Abseil preference) are practical choices for that codebase: check the
project before imposing them.

## Core rules

- Target C++20, not C++23; no compiler extensions; no modules.
- Headers are `.h`, self-contained, with `PROJECT_PATH_FILE_H_` guards; sources are `.cc`. Include
  what you use; avoid forward declarations.
- Code goes in a namespace; no `using namespace`, no inline namespaces.
- No static-storage objects with non-trivial destructors; globals are constant-initialized
  (`constexpr`, `constinit`).
- `struct` only for passive data; single-argument constructors are `explicit`; state copy and move
  support; data members of classes are `private`; `override` or `final`, not `virtual`.
- Prefer return values to output parameters; prefer short functions (think at about 40 lines).
- Prefer a single owner and `std::unique_ptr`; shared ownership needs a very good reason.
- No exceptions, no range views or `|` pipelines, no user-defined literals, no `<filesystem>`.
- No C casts; `auto` only when it makes code clearer or safer; prefer `++i`; only `int` among
  built-in integer types, `int64_t` when big, avoid unsigned for non-negativity.
- Names: `TypeName`, `FunctionName`, `variable_name`, `class_member_`, `kConstantName`,
  `namespace_name`, `MACRO_NAME`.
- 80 columns, 2 spaces, no tabs, `char* p`, unindented namespace bodies.

## How to work

**Writing:** read the neighbouring code and build flags first. Write the header's contract and
comments before the implementation.

**Reviewing:** report bugs and lifetime risks first, then guide departures, then preferences. For
each, give the line, what breaks or which rule it departs from, and the fix. Keep the rule's
strength ("avoid" is not "forbidden"). Label anything from `modern-practice.md` or `tooling.md` as
not from the guide.

**Editing:** match the file. Do not reformat lines you have no other reason to change.

**Finish by** building with warnings on, running tests (with sanitizers if possible), and running
`clang-format`, `clang-tidy` and `cpplint` if present. Say which you could not run.

## References

| File | Read it when |
|---|---|
| [references/headers-and-scoping.md](references/headers-and-scoping.md) | Headers, includes, namespaces, linkage, static and local variables |
| [references/classes-and-functions.md](references/classes-and-functions.md) | Classes, inheritance, operators, parameters, overloads |
| [references/language-features.md](references/language-features.md) | Ownership, errors, casts, types, `auto`, lambdas, templates, libraries |
| [references/naming-and-comments.md](references/naming-and-comments.md) | Naming, comments, TODOs, inclusive language |
| [references/formatting.md](references/formatting.md) | Layout rules and the exceptions to all rules |
| [references/modern-practice.md](references/modern-practice.md) | Not from Google: language status, compilers, dated or wrong examples in the guide |
| [references/tooling.md](references/tooling.md) | Not from Google: setting up format, lint, test and CI |
| [assets/.clang-format](assets/.clang-format), [assets/.clang-tidy](assets/.clang-tidy), [assets/CPPLINT.cfg](assets/CPPLINT.cfg) | Starting configuration (untested) |

## Source and license

Adapted from the Google C++ Style Guide, © Google, licensed
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); its code samples are licensed
[Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Rules are restated and condensed,
examples are shortened or rewritten, and material not in the guide is added in
`modern-practice.md`, `tooling.md` and `assets/`. Google does not endorse this skill. Guide text as
fetched on 2026-12-24.

_Created using Anthropic Claude._
