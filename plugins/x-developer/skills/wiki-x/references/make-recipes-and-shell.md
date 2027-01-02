# Recipes and the shell

Each recipe line is handed to its own shell, which makes short lines that call scripts the reliable form.

## Key ideas

- State such as `cd` or a shell variable does not carry to the next line.
- A pipeline reports only its last command unless `pipefail` is on.
- Script files can be linted, tested and run without Make.

## How to apply

- One command per line; move anything with branches or loops to a script.
- Write `$$` for the shell's dollar sign and `$(MAKE)` for a sub-make.

## Watch out for

- `.SHELLFLAGS` and `.ONESHELL` are silently ignored by GNU Make 3.81.
- A leading `-` hides failures.

## Related

- [make-portability-and-maintenance](make-portability-and-maintenance.md)

## Sources

- https://google.github.io/styleguide/shellguide.html

_Created using Anthropic Claude._
