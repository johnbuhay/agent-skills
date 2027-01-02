# Layout, strings and resources (guide sections 3.1-3.7, 3.10, 3.11, 3.13, 3.14)

Restated from the Google Python Style Guide.

## Contents

Semicolons, line length, parentheses, indentation, trailing commas, blank lines, whitespace,
shebang, strings, logging, error messages, resources, import formatting, statements.

The guide notes that many teams use Black or Pyink to settle formatting.

## Semicolons and line length (3.1, 3.2)

- No semicolons, neither as terminators nor to join statements.
- Maximum 80 characters. Exceptions: long imports; URLs, pathnames or long flags in comments;
  long module-level string constants without whitespace (URLs, paths); pylint disable comments.
- Docstring summary lines must still fit in 80.
- Otherwise, if Black or Pyink cannot shorten a line, it may exceed the limit; break it by hand
  when sensible.
- No backslash continuation. Use implied joining in `()`, `[]`, `{}`, adding parentheses if
  needed. A backslash-escaped newline inside a string is allowed.
- Break at the highest syntactic level; break twice at the same level.
- Put a long URL in a comment on its own line; do not split it.

```python
if (width == 0 and height == 0 and
    color == 'red' and emphasis == 'strong'):
    ...

with (
    very_long_first_expression() as spam,
    third_thing() as eggs,
):
    place_order(eggs, spam)
```

## Parentheses (3.3)

- Sparingly. Optional around tuples. Not in `return` or conditions except for line continuation
  or to mark a tuple. `onesie = (foo,)` is clearer than a bare trailing comma.

## Indentation and trailing commas (3.4)

- 4 spaces, never tabs.
- Wrapped lines either align with the opening bracket, or use a 4-space hanging indent with
  nothing after the bracket on the first line. No 2-space hanging indent. In dicts, indent a value
  moved to its own line.
- A closing bracket may end the last line, or sit on its own line indented like the opening line.
- Trailing commas are recommended only when the closing bracket is not on the last element's line,
  and for one-element tuples. A trailing comma also tells Black or Pyink to explode the container
  one item per line.

## Blank lines and whitespace (3.5, 3.6)

- Two blank lines between top-level definitions; one between methods, and between a class
  docstring and the first method; none after a `def` line. Single blank lines inside functions as
  judged. Comments may sit just before a definition (consider moving them into the docstring).
- No space inside brackets; none before `,` `;` `:`; one after them except at line end.
- No space before the bracket of a call, index or slice.
- No trailing whitespace.
- One space around assignment, comparisons (including `in`, `is`) and booleans; use judgment for
  arithmetic operators.
- No spaces around `=` for keyword arguments and defaults, except when annotated:
  `def f(real, imag: float = 0.0)` and `f(r=1, imag=0.0)`.
- Do not vertically align `:`, `=` or `#` across lines.

## Shebang (3.7)

- Most files need none. A program's main file starts `#!/usr/bin/env python3` (works with
  virtualenvs) or `#!/usr/bin/python3` (PEP 394). Only needed on directly executed files.

## Strings (3.10)

- Format with an f-string, `%` or `.format`, even if all parts are strings. Joining two values
  with `+` is fine; formatting with `+` is not (`'name: ' + name + '; n: ' + str(n)`).
- Do not build a string with `+`/`+=` in a loop (possibly quadratic): append to a list and
  `''.join`, or write to `io.StringIO`.
- Pick `'` or `"` per file and stick to it; use the other to avoid escapes.
- Prefer `"""` for multi-line strings; `'''` only for non-docstrings in projects that use `'`
  everywhere. Docstrings are always `"""`.
- To avoid indentation ending up in a multi-line string, use adjacent literals or
  `textwrap.dedent()`.

```python
long_string = textwrap.dedent("""\
    Common leading spaces
    are removed.""")
```

## Logging (3.10.1)

- For APIs that take a `%` pattern, pass a string literal (never an f-string) first and the values
  as further arguments. Some backends index the pattern, and nothing is rendered for disabled
  levels.

```python
logging.info('Current $PAGER is: %s', os.getenv('PAGER', default=''))
```

## Error messages (3.10.2)

Exception and user-facing messages should:

1. match the actual condition precisely (do not guess a cause in a generic `except OSError`);
2. make interpolated values clearly identifiable;
3. be easy to grep.

```python
if not 0 <= p <= 1:          # also rejects NaN, unlike `p < 0 or p > 1`
    raise ValueError(f'Not a probability: {p=}')

logging.warning('Could not remove directory (reason: %r): %r', error, workdir)
```

## Files, sockets and other resources (3.11)

- Close files, sockets and anything similar when done: database connections, mmaps, h5py files,
  pyplot figures.
- Do not tie a resource's lifetime to garbage collection: `__del__` timing is not guaranteed and
  stray references keep objects alive.
- Prefer `with`; use `contextlib.closing()` for objects without context-manager support.
- If a context manager is infeasible, document how the lifetime is managed.

## Import formatting (3.13)

- One import per line (`import os, sys` is wrong); several `typing` or `collections.abc` names on
  one line are fine.
- At the top, after module comments and docstring, before globals and constants.
- Groups, most generic first: `__future__`; standard library; third party; repository
  sub-packages. A separate "same top-level package" group is deprecated.
- Within a group, sort case-insensitively by full module path. Blank lines between groups are
  optional.

## Statements (3.14)

- Generally one per line. `if foo: bar(foo)` is allowed if it fits and has no `else`. Never put
  `try`/`except` clauses on one line with their bodies.
