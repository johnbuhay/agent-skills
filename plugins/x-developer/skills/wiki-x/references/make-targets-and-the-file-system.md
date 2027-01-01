# Targets and the file system

Make decides what to do from file names and timestamps, so a rule that misdescribes files gives wrong results quietly.

## Key ideas

- A task that creates no file needs `.PHONY`, or a file of that name stops it running.
- A file rule should create exactly the file it names; several outputs need a stamp file.
- Directories go after `|` so their timestamps do not force rebuilds.

## How to apply

- List every input, including the script that produces the output.
- Set `.DELETE_ON_ERROR:` to discard half-written outputs.

## Watch out for

- A phony target and an output directory with one name give a circular dependency.
- `a b: src` is two rules sharing a recipe, so the recipe runs for each.
- `clean` and `build` in one `-j` run can race.

## Related

- [make-portability-and-maintenance](make-portability-and-maintenance.md)

## Sources

- https://www.gnu.org/software/make/manual/html_node/Phony-Targets.html
- https://make.mad-scientist.net/papers/rules-of-makefiles/

_Created using Anthropic Claude._
