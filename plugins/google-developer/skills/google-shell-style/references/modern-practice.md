# Modern practice

**Nothing in this file is a rule from the Google guide.** It covers what the guide leaves out or
gets wrong, as of 2026-12-24. The behaviours marked "3.2" were run on macOS `/bin/bash` 3.2.57.

## `#!/bin/bash` on macOS is bash 3.2

The guide requires `#!/bin/bash`. On macOS that is 3.2, even when a newer bash (5.3 is current) is
installed elsewhere. If a script may run on a Mac, do not use:

| Feature | In 3.2 | Use instead |
|---|---|---|
| `readarray`, `mapfile` (the guide suggests `readarray`) | not found | `while IFS= read -r line` with process substitution |
| `declare -A` | invalid option | parallel arrays, or another language |
| `${var,,}`, `${var^^}` | bad substitution | `tr` |
| `"${empty[@]}"` under `set -u` | unbound variable | `${empty[@]+"${empty[@]}"}` |

If a script truly needs bash 4 or later, `#!/usr/bin/env bash` plus a version check is a
reasonable departure from the guide. State it in the file header.

## Strict mode

The guide says to set options with `set` but does not say which. `set -euo pipefail` is a common
starting point. It is a safety net, not a substitute for checking return values:

- `-e` is ignored inside a function called from `if`, `&&`, `||` or `!`: the function carries on
  past failures (3.2).
- `local v="$(cmd)"` hides the failure of `cmd` (3.2). Declare first, then assign.
- With `-e`, `cmd; if (( $? != 0 ))` never reaches the test when `cmd` fails. The guide shows this
  form; use `if ! cmd; then` or `cmd || …`.
- `(( i++ ))` from zero returns status 1. It does **not** stop bash 3.2 but does stop newer bash,
  so it can pass on a Mac and fail in CI. Write `i=$(( i + 1 ))`.
- With `pipefail`, `producer | grep -q x` can fail although `x` was found, because the producer is
  killed when `grep` exits early. ShellCheck 0.12 warns about this (SC2337).

In a library meant to be sourced, do not set options: they change the caller's shell.

## Errors in the guide's examples

| Example | Problem | Fix |
|---|---|---|
| `=~ foo:(\d+)` | Bash regexes are POSIX ERE; `\d` does not match digits (3.2) | `foo:([0-9]+)`, with the pattern in a variable |
| `sed -e 's/foo:\([0-9]\)/\1/'` set against that regex | Captures one digit and keeps the surrounding text; not equivalent | Use `BASH_REMATCH` |
| `while read line` | Backslashes are interpreted | `while IFS= read -r line` |
| `grep -cP` | `-P` is not in macOS `grep` | `grep -E` |
| `error "…"` in `case` examples | No `error` function is defined; the guide's helper is `err` | Define what you call |

## Habits worth adding

- `mktemp` for temporary files and `trap 'rm -rf "${tmp_dir}"' EXIT` to remove them.
- `--` before file arguments: `rm -- "${file}"`.
- `command -v tool >/dev/null` to check dependencies, not `which`.
- `printf '%s\n' "${value}"` when the value may start with `-` or contain backslashes; `echo`
  may treat it as an option.
- A `--help` text, and a dry run by default for anything that deletes or publishes.
- Never put secrets in arguments (visible in `ps`) or print them under `set -x`.

## Workflows and CI

Keep script bodies in files, not inline in pipeline YAML, so that ShellCheck can check them and
people can run them without the CI service. Expose them through `make` targets; see
[tooling.md](tooling.md).
