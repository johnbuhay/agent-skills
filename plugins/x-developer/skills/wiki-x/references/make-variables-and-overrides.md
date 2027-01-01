# Variables and overrides

The assignment operator decides when a value is computed and who is allowed to change it.

## Key ideas

- `:=` computes once; `=` computes again at every use; `?=` yields to the environment.
- Command-line assignments beat the file; environment variables do not beat `:=`.
- Running programs through variables lets callers substitute them without editing.

## How to apply

- Default to `:=`, and use `?=` only for settings meant to be changed.
- Keep option variables such as `PYTHONFLAGS` free for the caller.

## Watch out for

- `$(shell ...)` behind `=` can run many times.
- `rm -rf` on a variable is dangerous when the variable is wrong.

## Sources

- https://www.gnu.org/prep/standards/html_node/Command-Variables.html

_Created using Anthropic Claude._
