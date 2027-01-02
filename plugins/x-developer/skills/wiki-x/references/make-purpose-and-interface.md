# Makefile purpose and interface

A Makefile is the front door to a project: it names the tasks and knows which files are built from which.

## Key ideas

- Make has two jobs, running named tasks and rebuilding files whose inputs changed; keep both visible.
- Conventional target names (`build`, `test`, `check`, `lint`, `clean`, `install`) let newcomers guess.
- The same targets should serve people and CI, so that a CI outage does not stop the work.

## How to apply

- Make the default goal harmless, for example a `help` listing.
- Keep logic in script files and let targets call them.

## Watch out for

- Treating Make as a scripting language.
- GNU's conventions make `all` the default goal; a `help` default is a different choice, so state it.

## Related

- [make-recipes-and-shell](make-recipes-and-shell.md)

## Sources

- https://www.gnu.org/prep/standards/html_node/Standard-Targets.html

_Created using Anthropic Claude._
