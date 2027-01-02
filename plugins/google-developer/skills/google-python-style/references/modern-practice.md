# Modern practice

**Nothing in this file is a rule from the Google guide.** Versions were checked on 2026-12-24
against PyPI, endoflife.date, python.org "What's New" and the `typing` documentation.

## Python versions

| Version | State |
|---|---|
| 3.15.3 | current feature release (What's New for 3.15) |
| 3.14.11, 3.13.18, 3.12.16, 3.11.18 | supported (3.11 ends October 2027) |
| 3.10 and older | end of life (3.10 on 2026-10-01) |

## Which syntax needs which version

| Guide advice | Needs |
|---|---|
| `X \| None` | 3.10 |
| `Self` from `typing` | 3.11 |
| `type` aliases, `class C[T]`, `def f[T]()`, `typing.override` | 3.12 (older: `typing_extensions` for `override`, `TypeAlias` for aliases) |

## Changes since the guide's advice was written

- **`from __future__ import annotations` is slated for deprecation.** 3.14 defers annotation
  evaluation by default (PEP 649 and 749). The import still behaves as before; it is to be
  deprecated and later removed, but not before 3.13 reaches end of life in 2029. Code that only
  targets 3.14+ does not need it or quoted forward references. Code that supports 3.13 or older
  still needs one of the two for forward references.
- `from __future__ import generator_stop` matters only below 3.7; those versions are long dead.
- **`AnyStr` is deprecated** (3.13; warnings from 3.16; removal in 3.18). Use a constrained type
  parameter: `def f[S: (str, bytes)](x: S) -> S`.
- `TypeAlias` is deprecated since 3.12 in favour of `type` (no removal planned).
- On 3.12+, `def first[T](x: Sequence[T]) -> T` replaces module-level `TypeVar`/`ParamSpec`; the
  guide shows only the old form for type variables.
- 3.14 lets `except A, B:` omit parentheses when there is no `as`, and warns on `return`,
  `break` or `continue` that leave a `finally` block.
- 3.14 officially supports the free-threaded build, which makes the guide's "do not rely on
  atomicity" rule more important.
- 3.15 adds explicit `lazy import` (PEP 810), an alternative to some `TYPE_CHECKING` or
  in-function imports on 3.15-only code. It also makes UTF-8 the default encoding; code for older
  versions should still pass `encoding=`.

## Errors and dated advice in the guide

| Guide text | Problem |
|---|---|
| Lexical scoping: a nested function cannot assign to enclosing names | It can with `nonlocal` |
| Catch `StandardError` (listed as forbidden) | No such class in Python 3; also avoid bare `BaseException` |
| `contextlib.closing(urllib.urlopen(...))` | Python 2 API. Use `urllib.request.urlopen`, whose response is already a context manager |
| Typing imports example `-> List[...]` split after `->` | Syntax error without brackets around the return type |
| Type variable example `def next(l: list[_T])` | Shadows the built-in `next`; `l` is an ambiguous name |
| Conditional imports must be strings "for 3.6" | 3.6 is end of life; strings are still needed at runtime before 3.14 without the future import |
| `Raises: IOError` | `IOError` is an alias of `OSError`; write `OSError` |
| One long-string example joins literals with `+` (the next one does not) | The `+` is unnecessary: adjacent literals concatenate |

## Google's pylintrc

Read before adopting it (415 lines, fetched 2026-12-24):

- It disables all refactoring (`R`) checks and `missing-function-docstring`, so passing pylint
  does not show docstring compliance.
- Its naming patterns accept CamelCase functions and lower-case constants.
- It disables many Python 2 era message names. Current pylint may report some as unknown or
  useless options; this was **not run**.

## Tools

| Tool | Version on PyPI | Notes |
|---|---|---|
| pylint | 4.2.1 | what the guide asks for |
| Pyink / Black | 26.5.1 / 26.12.0 | the formatters the guide names |
| Ruff | 0.17.8 | formatter and linter; covers part of pylint, not all |
| Pyrefly | 1.5.3 | the checker the guide names |
| mypy / Pyright / ty | 2.5.0 / 1.1.414 / 1.5.0 | alternatives |
| pytype | 2024.10.11 | no release since; do not adopt for new work |
| uv | 0.14.0 | environments and running tools |

No common linter is known to enforce the "import modules, not symbols" rule out of the box; check
it in review. Project setup, CI and type checker configuration are in `python-development`.
