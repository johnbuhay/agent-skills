---
name: google-python-style
description: Write, review and refactor Python to Google's Python Style Guide, with current tooling (pylint, Pyink or Black, Ruff, a type checker). Use when the user asks for Google style Python, mentions pyguide, Google docstrings (Args, Returns, Raises), Google import rules or Google's pylintrc, asks for a Python style review against Google's guide, or works in a repository that declares it follows that guide.
license: CC-BY-3.0
metadata:
  short_description: Write and review Python in Google's style, with current tooling.
  license_url: https://creativecommons.org/licenses/by/3.0/
  category: Development
---

<!--
Copyright (c) 2026 John Buhay
This work is licensed under the Creative Commons Attribution 3.0 Unported License.
To view a copy of this license, visit https://creativecommons.org/licenses/by/3.0/
-->

# Google Python style

Rules from the [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html),
plus current-version notes that are **not** from Google. The two are kept in separate files so a
review can say which is which.

This skill covers style as Google defines it. The `python-development` skill covers design,
testing, tooling, services and performance, and builds on `software-craftsmanship`. Load those
for that work; do not repeat it here.

## Which rule wins

1. The project's own conventions, and the style already in a file you are editing. Where
   `python-development` states a project or workspace convention (79 columns, Ruff, PEP 723
   `uv run` shebang, symbol imports in its examples), that convention beats this guide.
2. This guide.
3. Consistency, as a tie breaker only. It does not justify keeping an old style where a newer one
   is clearly better.

## Core rules

- Run pylint; suppress a wrong warning by symbolic name, with a reason if the name is not enough.
- Import packages and modules, not classes or functions (`typing`, `collections.abc`,
  `typing_extensions` symbols are exempt). Full package paths, no relative imports.
- No catch-all `except:` or `except Exception` unless re-raising or isolating. Small `try` blocks.
  `assert` never carries program logic.
- No mutable global state; no mutable default arguments.
- Simple comprehensions only: one `for`, at most one filter.
- `is None` for None; implicit false for empty sequences; integers may be compared with `0` explicitly.
- No `staticmethod` (unless an API forces it), no power features (metaclasses, import hacks,
  `__del__` cleanup, and so on).
- 80 columns, 4 spaces, no backslash continuation, no semicolons.
- `"""` docstrings with `Args:`, `Returns:`/`Yields:`, `Raises:` for public, large or non-obvious
  functions.
- `%` placeholders, not f-strings, as logging patterns. Close resources with `with`.
- `module_name`, `ClassName`, `function_name`, `CONSTANT_NAME`, `_internal`.
- Annotate at least public APIs and type-check them.
- Code at module level runs on import: put the program in `main()` behind
  `if __name__ == '__main__':`.

## How to work

**Writing:** read the neighbouring code first, then apply the rules above and the reference file
for what you are writing.

**Reviewing:** report bugs first, then guide departures, then preferences. For each, give the
line, what breaks or which rule it departs from, and the fix. Label anything from
`modern-practice.md` as not from the guide. Do not report a rule the project overrides.

**Editing:** match the file. Do not reformat lines you have no other reason to change; offer a
formatting pass as a separate change.

**Finish by running** the project's formatter, linter, type checker and tests (for a new project:
Pyink or Black or `ruff format`, then pylint, then a type checker). Say which you could not run.

## References

| File | Read it when |
|---|---|
| [references/language-rules.md](references/language-rules.md) | Lint, imports, exceptions, globals, comprehensions, lambdas, defaults, properties, truthiness, decorators, threading, power features, `__future__` |
| [references/layout-and-strings.md](references/layout-and-strings.md) | Line length, indentation, whitespace, strings, logging, error messages, resources, import order, statements |
| [references/naming-and-docs.md](references/naming-and-docs.md) | Docstrings, comments, TODOs, accessors, naming, `main`, function length |
| [references/type-annotations.md](references/type-annotations.md) | Annotating, aliases, generics, typing imports, circular imports |
| [references/modern-practice.md](references/modern-practice.md) | Choosing syntax for a Python version, choosing tools, or copying a guide example (not from Google) |
| [assets/ruff.toml](assets/ruff.toml) | Adding Ruff settings that approximate the guide (untested) |

## Source and license

Adapted from the Google Python Style Guide, © Google, licensed
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); its code samples are licensed
[Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Rules are restated and condensed,
examples are shortened or rewritten, and material not in the guide is added in
`modern-practice.md` and `assets/`. Google does not endorse this skill. Guide text as fetched on
2026-12-24.

_Created using Anthropic Claude._
