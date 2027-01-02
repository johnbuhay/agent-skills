---
name: google-typescript-style
description: Write, review and refactor TypeScript to Google's TypeScript Style Guide with current tooling (tsc, typescript-eslint, gts, Prettier). Use whenever the user asks to write, fix, review, lint or format TypeScript or TSX, to apply "Google style" or gts to a project, to set up TypeScript linting or tsconfig, or to settle a TypeScript style question (imports, exports, naming, classes, types, any, enums, JSDoc), even if they do not mention Google or a style guide.
license: CC-BY-3.0
metadata:
  short_description: Write and review TypeScript in Google's style, with current tooling.
  license_url: https://creativecommons.org/licenses/by/3.0/
  category: Development
---

<!--
Copyright (c) 2026 John Buhay
This work is licensed under the Creative Commons Attribution 3.0 Unported License.
To view a copy of this license, visit https://creativecommons.org/licenses/by/3.0/
-->

# Google TypeScript style

Rules from the [Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html),
plus the compiler and tooling changes the guide does not cover. The two are kept apart so that a
review can say which is which.

**Strength.** The guide uses RFC 2119 words: *prefer* and *avoid* mean *should* and *should not*,
and a plain statement or instruction means *must*. Its examples only illustrate; do not enforce a
formatting choice that appears only in an example.

## Which rule wins

1. What the compiler, framework or runtime in use requires (this skill's addition, not the guide's).
2. For a brand new file: this guide, whatever nearby files do.
3. For an existing file not in this style: preferably reformat first (as a separate change);
   otherwise keep new code consistent with the file, but never break a guide rule.
4. Where the guide is silent: the same file, then the same directory.

The guide is written for code meant to be imported into Google, and says it may not fit elsewhere.
A project's own documented rules are a reasonable reason to differ; say so when you follow them.

## Core rules (all *must* unless marked)

- Named exports only; no default exports, no `export let`, no `namespace`, no `require`.
- `const` by default, `let` if reassigned, never `var`; one variable per declaration.
- Single quotes; semicolons written out; braces on control blocks (a one-line `if` may omit them);
  `===`/`!==` (`== null` is allowed).
- `function` declarations for named functions (*prefer*); arrow functions, not function
  expressions (except generators or a needed `this` rebind).
- No `#private`; use `private`/`protected`, `readonly`, parameter properties. Never write `public`
  except on a non-readonly parameter property.
- Exported API has the explicit types that `isolatedDeclarations` would need, including `: void`.
- `interface` for object shapes; `T[]` for simple element types, `Array<T>` otherwise.
- Consider not using `any`; use a precise type or `unknown`. Type assertions and `!` *should not* appear
  without an obvious or stated reason. Assertions use `as`.
- Throw only `Error` objects, with `new`. Every `switch` has a `default`, last.
- No `@ts-ignore`, `@ts-nocheck` or `@ts-expect-error` (the last *may* appear in unit tests).
- *Should*: `UpperCamelCase` types, `lowerCamelCase` values, `CONSTANT_CASE` global constants,
  no `I` prefix on interfaces unless idiomatic. No `_` suffix (*must*).
- `/** */` for users of the code, `//` for implementation notes; no types in JSDoc.

## How to work

**Writing:** check the TypeScript version and `tsconfig.json` first, then apply the rules. For a
new project, see [assets/](assets/) and [references/today.md](references/today.md).

**Reviewing:** report bugs first, then guide departures with their strength (*must* or *should*),
then preferences. For each, give the line, what breaks or which rule it departs from, and the fix.
Label anything from `today.md` as not from the guide.

**Editing an existing file:** existing code need not all be updated, but a file with significant
changes is expected to conform. Keep style fixes that are not the point of the change separate.

**Finish by running** the project's own type check, lint, format check and tests (typically
`tsc --noEmit`, `eslint`, `prettier --check`). Say which you could not run.

## References

| File | Read it for |
|---|---|
| [references/source-and-language.md](references/source-and-language.md) | Files, imports, exports, variables, literals, classes |
| [references/functions-and-control.md](references/functions-and-control.md) | Functions, `this`, strings, coercion, control flow, errors, assertions, decorators, banned features |
| [references/naming-and-types.md](references/naming-and-types.md) | Naming and the type system |
| [references/comments-and-policies.md](references/comments-and-policies.md) | Compiler requirements, comments, JSDoc, consistency, deprecation, generated code |
| [references/today.md](references/today.md) | **Not Google.** TypeScript 6 and 7, typescript-eslint, gts, errors and dated advice in the guide |
| [assets/eslint.config.mjs](assets/eslint.config.mjs), [assets/tsconfig.json](assets/tsconfig.json), [assets/.prettierrc.json](assets/.prettierrc.json) | Starting config (not Google's; adapt it) |

## Source and license

Adapted from the Google TypeScript Style Guide, © Google, licensed
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); its code samples are licensed
[Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Rules are restated and condensed,
examples are shortened or rewritten, and material not in the guide is added in `today.md` and
`assets/`. Google does not endorse this skill. Guide text as of 2026-12-24 (last source change
2026-10-29).

_Created using Anthropic Claude._
