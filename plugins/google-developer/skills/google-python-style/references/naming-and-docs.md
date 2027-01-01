# Docstrings, comments, naming and structure (guide sections 3.8, 3.12, 3.15-3.18)

Restated from the Google Python Style Guide.

## Contents

Docstring form, modules and tests, functions, overrides, classes, comments, TODOs, getters and
setters, naming, file names, main, function length, consistency.

## Docstring form (3.8.1)

- `"""` always (PEP 257). A one-line summary of at most 80 characters ending in `.`, `?` or `!`;
  then a blank line and the rest, aligned with the first quote.

## Modules and tests (3.8.2)

- Every file should have the project's licence boilerplate.
- Files should start with a docstring describing contents and usage, optionally listing exports and a
  usage example.
- Test modules, `TestCase` subclasses and their `test_` methods need no docstring. Write one only if it
  adds information (how to run, unusual setup, golden-file update command). `"""Tests for
  foo.bar."""` adds nothing: omit it.

## Functions and methods (3.8.3)

Includes methods, generators and properties.

- Mandatory if the function is public API, non-trivial in size, or has non-obvious logic.
- Enough to write a call without reading the body: calling syntax and semantics, not
  implementation, except where it affects use (mutating an argument must be stated).
- Descriptive (`Fetches rows.`) or imperative (`Fetch rows.`), consistent within a file. A
  `@property` reads like an attribute (`"""The Bigtable path."""`).
- Sections have a heading ending in `:` and a hanging indent of 2 or 4 spaces, consistent in the
  file. They may be omitted when name and signature make a one-liner enough.
  - `Args:` each parameter by name, then colon and space or newline and a description; continued
    lines indented 2 or 4 more. State types only if not annotated. List `*foo` and `**bar` so.
  - `Returns:` or `Yields:` the meaning, plus type information the annotation lacks. Not needed
    for `None`, or if the summary starts with Return(s)/Yield(s) and says enough. Describe a tuple
    as one value ("A tuple (mat_a, mat_b), where ..."), not NumPy-style multiple returns.
    `Yields:` describes what `next()` returns, not the generator.
  - `Raises:` the exceptions relevant to the interface. Do not list ones raised because the caller
    broke the documented contract.
- A decorated function documents its behaviour after decoration.

```python
def fetch_rows(
    table: Table,
    keys: Sequence[bytes | str],
    require_all_keys: bool = False,
) -> Mapping[bytes, tuple[str, ...]]:
    """Fetches rows from a table.

    Args:
        table: An open Table.
        keys: Keys of the rows to fetch; str keys are UTF-8 encoded.
        require_all_keys: If True, return only rows with all keys set.

    Returns:
        A dict mapping each found key, as bytes, to its row.

    Raises:
        OSError: The table could not be read.
    """
```

### Overridden methods

- No docstring needed if decorated `@override`, unless it materially refines the contract or
  adds details such as side effects; then document at least the differences. Without
  `@override`, a docstring is required. With it, a trivial `"""See base class."""` adds nothing.

## Classes (3.8.4)

- Classes should have a docstring under the `class` line, starting with a one-line summary of what an instance
  represents. Not "Class that ..."; for exceptions, say what it represents, not when it is raised
  (`"""No more cheese is available."""`).
- Public attributes (not properties) go in an `Attributes:` section formatted like `Args:`.
- A decorated class documents its behaviour after decoration.

## Block and inline comments (3.8.5, 3.8.6)

- Comment tricky code: if you would have to explain it in review, explain it now. Longer notes go
  before the operation, short ones at the end of the line.
- At least 2 spaces before an inline `#`, and at least one after it.
- Never narrate what the code does; assume the reader knows Python better than you, not your
  intent.
- Write readable prose with proper capitalisation, punctuation and spelling. Short end-of-line
  comments may be less formal, consistently.

## TODO comments (3.12)

- For temporary, short-term or good-enough code.
- Format: `# TODO(<context link>): <explanation>`, preferably a bug link:
  `# TODO(example.com/12345): Investigate cpufreq.`
- The older `# TODO: example.com/12345 - ...` is discouraged in new code.
- Avoid naming a person or team as the context.
- "Do X later" needs a specific date or event; an issue is ideal.

## Getters and setters (3.15)

- Use them when getting or setting has a meaningful role: complex or costly now or plausibly
  later, or setting invalidates or rebuilds state.
- If they only read and write an attribute, make it public. Simple logic may be a property.
- Name them `get_foo()` / `set_foo()`.
- When moving from a property to accessors, do not keep the property bound to them: old callers
  should fail visibly.

## Naming (3.16)

| Kind | Public | Internal |
|---|---|---|
| Package | `lower_with_under` | |
| Module | `lower_with_under` | `_lower_with_under` |
| Class | `CapWords` | `_CapWords` |
| Exception | `CapWords` (ending `Error`) | |
| Function, method | `lower_with_under()` | `_lower_with_under()` |
| Global or class constant | `CAPS_WITH_UNDER` | `_CAPS_WITH_UNDER` |
| Global or class variable, instance variable | `lower_with_under` | `_lower_with_under` |
| Parameter, local | `lower_with_under` | |

- Descriptive names; descriptiveness in proportion to scope. No ambiguous or project-private
  abbreviations, none made by deleting letters.
- Single characters only for: counters and iterators (`i`, `j`, `k`, `v`), `e` in `except`, `f`
  for a file in `with`, private unconstrained type variables, and established mathematical
  notation.
- Also avoid: dashes in module or package names; `__double_underscore__` names (reserved);
  offensive terms; needless type suffixes (`id_to_name_dict`).
- Follow PEP 8, including all capitals for acronyms (`HTTPServerError`).
- `_` marks internal; tests may access protected constants. Discourage `__name` mangling.
- Related classes and functions belong in one module; one class per module is not required.
- New tests use `test_<method>_<state>`. For legacy CapWords modules,
  `test<Method>_<state>` is possible.
- Exception: code tightly coupled to non-Python code (FFI) may follow that code's convention.
- File names end in `.py`, with no dashes, so they can be imported and tested. For an
  extensionless command, use a symlink or a bash wrapper running `exec "$0.py" "$@"`.
- Mathematical notation: short names matching a paper or algorithm are preferred in heavily
  mathematical code. Cite the source; prefer descriptive names in public APIs; silence
  `invalid-name` narrowly (per line for a few, per block for many).

## Main (3.17)

- Executables put their work in `main()` behind `if __name__ == '__main__':`, so pydoc and tests
  can import them. With absl, `app.run(main)` where `main(argv)`; otherwise `main()`.
- Do not call functions or create objects at top level that should not happen on import.

## Function length (3.18)

- Prefer small, focused functions. No hard limit; past about 40 lines, consider splitting if it
  does not harm structure. Break up a hard-to-change function when working in it, if useful.

## Consistency (section 4)

- Match surrounding code (index suffixes, comment decoration). Consistency applies most locally
  and where the guide is silent, and does not justify keeping an old style without weighing the
  newer one.
