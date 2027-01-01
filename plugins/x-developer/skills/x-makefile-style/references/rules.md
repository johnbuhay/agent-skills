# Makefile rules

"Must" rules prevent wrong results. "Prefer" rules are for readers and may yield to local habit.

## Contents

Purpose, layout, targets, recipes, shell, variables, parallel and recursive runs, portability,
maintenance.

## Purpose

- Use Make for two things: building files from other files, and naming the tasks of a project.
- Prefer the common names so that newcomers can guess them: `all`, `build`, `test`, `check`,
  `lint`, `clean`, `install`, `uninstall`, `dist`.
- GNU's conventions make `all` the default goal. These rules make `help` the default instead, so a
  bare `make` does nothing surprising. Keep `all` as the default for packages that others build
  from source.
- Use a language's own build tool for compiling its code and let Make call it. Do not restate its
  dependency graph.

## Layout

Order: header comment (purpose, oldest Make, tools needed), preamble, settings, derived values,
default target, task targets, file rules, clean.

- Name the file `Makefile`; name included fragments `*.mk`.
- Recipes must start with a tab. A space there gives "missing separator".
- Put `.PHONY` immediately above its target so the two are added and removed together.
- Prefer readable repetition to clever machinery. Name a repeated path once in a variable; avoid
  `$(eval)`, generated rules and nested functions unless the plain form is clearly worse.
- Split into `scripts/` before splitting into many `.mk` files.

## Targets

- A task target must be `.PHONY`.
- A file target must create or update exactly `$@`.
- A tool that writes several files or none needs a stamp file as its target, touched only after
  success.
- Do not make a phony target a prerequisite of a file target: the file is then rebuilt every time.
- Directories must be order-only prerequisites (`| $(OUT_DIR)`), because their timestamps change
  whenever a file inside them does.
- `a b: src` declares two separate rules with one recipe, not one rule with two outputs.
- Set `.DELETE_ON_ERROR:` so a failed recipe does not leave a half-written target that looks new.

## Recipes

- Each line runs in its own shell: `cd`, variables and traps do not carry over.
- Call a script file for anything longer than one command. Pass it paths as arguments.
- Do not prefix `-` to ignore errors without a comment saying why failure is acceptable.
- Show commands. Use `@` only for output that is itself the message, such as `help`.
- Use `$@`, `$<` and `$^` rather than repeating file names.
- Write `$$` for a dollar sign the shell should see.
- Call a sub-make as `$(MAKE)`, never `make`.

## Shell

- Set `SHELL := /bin/bash` if recipes or habits assume bash.
- GNU Make 3.81 ignores `.SHELLFLAGS` and `.ONESHELL`. Do not rely on either while 3.81 is
  supported; put `set -euo pipefail` in scripts.
- If one recipe line needs a pipeline, move it to a script rather than adding flags to `SHELL`.
- Scripts follow `google-shell-style`, including rewriting long or intricate shell in another
  language.

## Variables

| Form | Use |
|---|---|
| `X := v` | Default. Expanded once, where written |
| `X ?= v` | A setting the caller or environment may override |
| `X = v` | Only when late expansion is intended; `$(shell ...)` here reruns on every use |
| `X += v` | Adding to a list |

- A command-line assignment (`make X=1`) beats the file. An environment variable does not beat
  `:=`, but does beat `?=`.
- Give programs and their options variables (`PYTHON`, `PYTHONFLAGS`), and leave the options
  variable for the caller.
- For installs, honour `PREFIX` and put `$(DESTDIR)` in front of paths in `install` and
  `uninstall` only.
- Do not rely on `.` being in `PATH`; write `scripts/x.sh` or `./x`.
- Never put credentials in a Makefile, and do not echo commands that contain them.

## Parallel and recursive runs

- Assume someone will run `make -j`. Every ordering that matters must be a declared dependency;
  left-to-right order of prerequisites is not one.
- Do not run `clean` in the same parallel invocation as a build. Use `make clean && make build`.
- Prefer one Makefile with included fragments to recursion, which hides dependencies across
  directories. A shell loop over sub-makes also hides failures and prevents parallel work.

## Portability

- Say "GNU Make" and a version, or write `.POSIX:` and use only POSIX features. Do not mix.
- Not usable on 3.81: `.RECIPEPREFIX`, `.ONESHELL`, `.SHELLFLAGS`. Some published advice depends
  on them; adopt it only if every user and runner has a newer Make.
- BSD and GNU versions of `sed`, `date`, `stat` and `xargs` differ. Handle that in scripts.

## Maintenance

- Change the help text in the same commit as the target.
- Before renaming or removing a target, search CI files, docs and other repositories for callers.
- Remove targets nobody runs.
- When a prerequisite is found missing, add it and check sibling rules for the same omission.
- Test the Makefile on a fresh clone occasionally; leftover files hide missing rules.

_Created using Anthropic Claude._
