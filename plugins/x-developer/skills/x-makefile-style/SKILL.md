---
name: x-makefile-style
description: Write, review and maintain Makefiles in the manner of Google's style guides - precedence, readability first, thin recipes that call script files, a documented help target, correct phony and file targets, safe clean, and macOS GNU Make 3.81 compatibility. Google publishes no Makefile guide; these are house rules built from GNU, POSIX and tool sources. Use when creating, editing, reviewing or debugging a Makefile or .mk file.
license: MIT
metadata:
  short_description: Makefile rules in the Google style-guide manner (not a Google guide)
  category: Development
---

# Makefile style, in the Google manner

**Google publishes no Makefile style guide.** These are house rules that borrow the approach of
Google's guides (an order of precedence, readability over cleverness, checks by machine) and take
their substance from GNU, POSIX and tool documentation. Never call a rule here "Google's".
[provenance.md](references/provenance.md) says where each one comes from.

## Precedence

1. What the project already does, and what its contributors and CI rely on.
2. The rules here.
3. For shell inside scripts and recipes, the `google-shell-style` skill.

Do not restyle a working Makefile while fixing something else in it.

## Core rules

1. **Purpose.** Make is the entry point for developer tasks and for building files from files. It is
   not a programming language: anything with branching or loops goes in a script file.
2. **Thin recipes.** One tool or one script per line. No inline programs, so that every step also
   runs without Make and without CI, and can be linted.
3. **GNU Make, declared version.** State the oldest version supported in the header. macOS
   `/usr/bin/make` is 3.81.
4. **Preamble.** Set `SHELL`, `.DEFAULT_GOAL`, `.DELETE_ON_ERROR`, `.SUFFIXES:` and
   `--no-builtin-rules --warn-undefined-variables`.
5. **Targets.** `.PHONY` for every target that is a task, declared beside its rule. A file target
   creates exactly `$@`. Never give a task and a directory the same name.
6. **Prerequisites.** List everything the result depends on, including the script that makes it.
   Directories go after `|`.
7. **Variables.** `:=` by default, `?=` for settings the caller may change, UPPER_CASE names,
   programs run through variables (`$(SHELLCHECK)`).
8. **Help.** `help` is the default goal; each public target has a `## ` description.
9. **Safety.** `clean` removes named outputs, never `rm -rf` of a variable. Targets that change
   remote or shared state default to a dry run and are never prerequisites of `all` or `check`.
10. **One front door.** CI runs the same targets that people do.

## Writing or changing a Makefile

1. Read the existing Makefile, its includes and the CI files that call it.
2. For a new one, start from [assets/Makefile](assets/Makefile).
3. Verify with the oldest supported `make`: `make`, `make -n <target>`, run the target twice (the
   second run should do no file work), then `make -j4 <target>` from a clean tree.
4. Run `shellcheck` on any script you touched.

## Reviewing

Report in this order: wrong results (missing prerequisites, ignored failures, races), data loss
risks, portability, maintainability, then layout. Say which findings you reproduced.

| Check | Symptom if wrong |
|---|---|
| Task target lacks `.PHONY` | "is up to date" when a file of that name exists |
| Phony target named like a directory | "Circular ... dependency dropped" |
| `cd` on its own recipe line | Next line runs in the original directory |
| Pipeline without `pipefail` | Failure reported as success |
| `a b: src` with one command meant to make both | Runs once per target |
| `clean` and `build` in one `-j` run | Output deleted or never built |

## Reference files

| File | Contents |
|---|---|
| [references/rules.md](references/rules.md) | Full rules with reasons, use and maintenance |
| [references/tools.md](references/tools.md) | Debugging flags, linters and formatters |
| [references/provenance.md](references/provenance.md) | Sources, what was tested, what was not |
| [assets/Makefile](assets/Makefile) | Starting template, run on GNU Make 3.81 |
| [assets/scripts/make-help.sh](assets/scripts/make-help.sh) | The `help` target's script |
| `wiki-x` skill, `index.md` (if installed) | Going deeper: targets/recipes/variables in depth, Make versus task runners |

_Created using Anthropic Claude._
