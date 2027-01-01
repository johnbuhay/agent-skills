---
name: google-objc-style
description: Write, review and refactor Objective-C and Objective-C++ to Google's Objective-C Style Guide, with current clang tooling and pitfalls. Use whenever the user asks to write, fix, review, format or lint Objective-C code (.h, .m, .mm), an iOS or macOS class, category, protocol, delegate or block, to check naming, nullability, BOOL, copy semantics or initializers, or to set up clang-format or clang-tidy for an Objective-C project, even if they do not mention Google or a style guide.
license: CC-BY-3.0
metadata:
  short_description: Write and review Objective-C in Google's style, with current tooling.
  license_url: https://creativecommons.org/licenses/by/3.0/
  category: Development
---

<!--
Copyright (c) 2026 John Buhay
This work is licensed under the Creative Commons Attribution 3.0 Unported License.
To view a copy of this license, visit https://creativecommons.org/licenses/by/3.0/
-->

# Google Objective-C style

Rules from the [Google Objective-C Style Guide](https://google.github.io/styleguide/objcguide.html),
plus current tooling and pitfalls it does not cover. The two are kept apart so that a review can
say which is which.

## Which rule wins

1. The project's own conventions, and the style already in the file you are editing.
2. This guide. Apple's Cocoa Coding Guidelines are to be read in addition to it.
3. Where the guide allows several options, pick one and use it throughout.

The guide's priorities: optimize for the reader, be consistent (in the codebase and with Apple's
SDKs), and keep only rules that pay for the effort of remembering them.

## Core rules

- Descriptive names, no non-standard abbreviations; acronyms in capitals (`URL`, `ID`).
- Prefix shared classes, protocols, functions and constants; three characters or more.
- Categories on shared or unowned classes: prefixed category name and `gtm_`-style method names.
- Ivars `_likeThis`; file-scope variables `gLikeThis`; constants `kLikeThis` only when file-local.
- `#import` Objective-C headers, `#include` C and C++ headers.
- Signed integers, except where a system interface needs unsigned.
- Every non-trivial interface and method has a comment.
- Mark designated initializers and override the superclass's. No `+new`.
- No `self.` accessors or method calls in `init` and `dealloc` when avoidable.
- `copy` anything that has a mutable variant when you keep it.
- Lightweight generics on every `NSArray`, `NSDictionary` and `NSSet`.
- Do not `@throw`; report errors with error objects.
- No `nil` check only to guard a message send.
- Never turn a number or pointer into a `BOOL` directly; never compare with `YES`.
- Avoid macros and nonstandard extensions.
- Spaces, 2 per level; 100 columns.

## How to work

**Writing:** read the neighbouring files first for prefix, comment and layout choices. Write the
header as the documented contract, then the implementation.

**Reviewing:** report defects first (ownership, initialization, `BOOL`, nullability, retain
cycles), then guide departures, then preferences. For each, give the line, what breaks or which
rule it departs from, and the fix. Label anything from `modern-practice.md` as not from the guide.

**Editing existing code:** match its style, including trailing-underscore ivars where the project
has them. Do not reformat untouched lines.

**Finish by checking:** build with warnings on, and run `clang-format` on changed lines and
`clang-tidy` if installed. Say which of these you could not run.

## Related skills

`software-craftsmanship` covers design and testing. For C++ code in `.mm` or shared headers, follow
the Google C++ Style Guide (a `google-cpp-style` skill, if installed).

## References

| File | Read it when |
|---|---|
| [references/naming-types-comments.md](references/naming-types-comments.md) | Naming, files, prefixes, declarations, integer types, comments, ownership notes |
| [references/language-and-cocoa.md](references/language-and-cocoa.md) | Macros, extensions, initializers, imports, mutability, `nil`, `BOOL`, delegates, Objective-C++ |
| [references/formatting.md](references/formatting.md) | Layout of methods, functions, conditionals, invocations, exceptions, `NOLINT` |
| [references/modern-practice.md](references/modern-practice.md) | Not from Google: versions, errors in the guide, tooling, Swift interoperability |
| [assets/.clang-format](assets/.clang-format), [assets/.clang-tidy](assets/.clang-tidy) | Adding lint and format settings to a repository (untested) |

## Source and license

Adapted from the Google Objective-C Style Guide, © Google, licensed
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); its code samples are licensed
[Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Rules are restated and condensed,
examples are shortened or rewritten, and material not in the guide is added in
`modern-practice.md` and `assets/`. Google does not endorse this skill. Guide text as published on
2026-12-24 (last source change 2026-12-16).

_Created using Anthropic Claude._
