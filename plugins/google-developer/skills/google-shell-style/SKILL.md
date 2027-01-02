---
name: google-shell-style
description: Write, review and refactor Bash scripts to Google's Shell Style Guide with current tooling (ShellCheck, shfmt, bats). Use whenever the user asks to write, fix, review, lint, format or test a shell or Bash script or library, to set up shell linting in a Makefile, pre-commit hook or CI, or to decide whether something should be a shell script at all, even if they do not mention Google or a style guide.
license: CC-BY-3.0
metadata:
  short_description: Write and review Bash scripts in Google's shell style, with current tooling.
  license_url: https://creativecommons.org/licenses/by/3.0/
  category: Development
---

<!--
Copyright (c) 2026 John Buhay
This work is licensed under the Creative Commons Attribution 3.0 Unported License.
To view a copy of this license, visit https://creativecommons.org/licenses/by/3.0/
-->

# Google shell style

Rules from the [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html),
plus the current tooling and pitfalls the guide does not cover. The two are kept apart so that a
review can say which is which.

## Which rule wins

1. The project's own conventions, and the style already in a file you are editing.
2. This guide.
3. Consistency, as a tie breaker only. It does not justify keeping an old style where a newer one
   is clearly better.

## Before writing a script

Bash is for small utilities and simple wrappers. Choose another language instead when:

- the script will pass about 100 lines, or has non-obvious control flow;
- performance matters;
- it needs data structures beyond flat lists;
- people other than the author could not easily maintain it.

Say so when you see this, and rewrite early because scripts grow. Do not rewrite a working script
unasked.

## Core rules

- `#!/bin/bash` for executables, with minimal flags; set options with `set` in the body.
- A comment at the top of every file says what it does.
- 2 spaces, no tabs; 80 columns.
- `; then` and `; do` on the same line as `if`, `for`, `while`.
- Quote every expansion; prefer `"${var}"`, but `"$1"`, `"$@"`, `"$?"` without braces.
- Lists and command arguments go in arrays, expanded as `"${array[@]}"`.
- `[[ … ]]` for tests, `(( … ))` for numbers, `$(…)` for substitution.
- `local` for function variables; declare and assign separately when the value comes from a
  command substitution.
- `lower_snake_case` functions and variables; `UPPER_SNAKE_CASE` for constants and exports, made
  `readonly` or `export`, at the top of the file.
- Once there is a second function, put the program in `main`, placed last, with `main "$@"` as the
  last line.
- Check return values. Errors go to stderr.
- No `eval`, no aliases, no `let`, `expr` or `$[…]`, no SUID or SGID.
- Run ShellCheck.

## How to work

**Writing:** start from [assets/template.sh](assets/template.sh).

**Reviewing:** report bugs first, then guide departures, then preferences. For each, give the line,
what breaks or which rule it departs from, and the fix. Label anything that comes from
`modern-practice.md` as not from the guide.

**Editing an existing script:** match its style. Do not reformat lines you have no other reason to
change; offer a formatting pass as a separate change.

**Always finish by running** `bash -n`, `shellcheck` and, if installed, `shfmt -d -i 2 -ci -bn`,
then run the script itself on a safe input. Say which of these you could not run.

## References

| File | Read it when |
|---|---|
| [references/style-rules.md](references/style-rules.md) | You need the exact rule: the whole guide, section by section, with examples |
| [references/modern-practice.md](references/modern-practice.md) | Writing for macOS, using `set -euo pipefail`, or copying an example from the guide |
| [references/tooling.md](references/tooling.md) | Setting up ShellCheck, shfmt, bats, a Makefile, pre-commit or CI |
| [assets/template.sh](assets/template.sh) | Starting a new script |
| [assets/.shellcheckrc](assets/.shellcheckrc), [assets/.editorconfig](assets/.editorconfig) | Adding lint and format settings to a repository |

## Source and license

Adapted from the Google Shell Style Guide, © Google, licensed
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); its code samples are licensed
[Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Rules are restated and condensed,
examples are shortened or rewritten, and material not in the guide is added in
`modern-practice.md`, `tooling.md` and `assets/`. Google does not endorse this skill. Guide text as
published on 2026-12-24 (last source change 2026-11-03).

_Created using Anthropic Claude._
