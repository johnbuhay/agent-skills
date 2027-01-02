# Modern practice (not from Google)

Nothing here is part of the Google guide. Versions and facts checked on 2026-12-24.

## Contents

- [Language and compilers](#language-and-compilers)
- [Problems in the guide's examples](#problems-in-the-guides-examples)
- [Guide rules that need judgment outside Google](#guide-rules-that-need-judgment-outside-google)
- [Related reading](#related-reading)

## Language and compilers

- The guide targets C++20. Newer standards exist (C++23, and C++26 work that compilers are starting
  to implement); using them departs from the guide.
- Always set the standard explicitly (`-std=c++20`, or `set(CMAKE_CXX_STANDARD 20)`). Defaults
  differ: GCC 16 defaults to GNU C++20
  ([changes](https://gcc.gnu.org/gcc-16/changes.html)), Clang 23 to GNU C++17. A `gnu++` default
  also enables extensions the guide bans, so prefer `c++20` with `CMAKE_CXX_EXTENSIONS OFF`.
- Latest releases: LLVM/Clang 23.1.8, GCC 16.2, Abseil 20260817.0, GoogleTest 1.18.0 (needs C++17
  or later). MSVC and Apple Clang status were not checked.
- `absl::down_cast` is in `absl/base/casts.h` in Abseil 20260817.0; older releases may lack it.

## Problems in the guide's examples

The guide itself says its snippets are not templates.

| Where | Problem | Use instead |
|---|---|---|
| Trailing return types | The leading-return comparison calls `declval` without `std::`, which does not compile as written | `decltype(std::declval<T&>() + std::declval<U&>())` |
| Floating-point literals | The "good" block declares `long double`, which the Floating-Point Types section bans | `double` |
| Lambda formatting | Uses erase with `std::remove_if`, older than C++20 | `std::erase_if(digits, pred);` |
| Lambda captures | Both `Schedule` examples lack a semicolon after the call | add it |

Also note:

- Exhaustive `switch` warnings need `-Wswitch` (in `-Wall`) and no `default`; add
  `-Werror=switch` to enforce. An enum can still hold a value with no enumerator, so handle the
  path after the switch ([TotW 147](https://abseil.io/tips/147)).
- Older Abseil tips write `absl::string_view`, `absl::make_unique` or `absl::optional`; in C++20
  code use the `std` forms unless the project says otherwise.
- Header constants: `inline constexpr`, not plain `constexpr`, which gives each translation unit
  its own copy ([TotW 140](https://abseil.io/tips/140)).

## Guide rules that need judgment outside Google

- Exceptions: the guide calls its own position practical, driven by Google's existing code. Follow
  the project. Without exceptions, common error types are `absl::Status`/`StatusOr`; C++23
  `std::expected` is outside the guide's C++20 target.
- `<filesystem>`, range views and modules are Google bans, not language defects. Do not flag them
  in a project that has chosen otherwise; do flag dangling-view risks.

## Related reading

- [Abseil Tips of the Week](https://abseil.io/tips/) (Google-written, not the style guide).
- [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/), a different rule set that
  disagrees on some points; do not mix silently.

_Created using Anthropic Claude._
