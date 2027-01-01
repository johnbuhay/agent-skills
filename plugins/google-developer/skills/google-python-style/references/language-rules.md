# Language rules (guide section 2)

Restated from the Google Python Style Guide. Version caveats are in
[modern-practice.md](modern-practice.md).

## Contents

Lint, imports, packages, exceptions, global state, nesting, comprehensions, iterators,
generators, lambdas, conditional expressions, default arguments, properties, truthiness, lexical
scoping, decorators, threading, power features, `__future__`, type analysis.

## Lint (2.1)

- Run pylint over the code with Google's
  [pylintrc](https://google.github.io/styleguide/pylintrc).
- Suppress inappropriate warnings so real ones stay visible:
  `def do_PUT(self):  # WSGI name, so pylint: disable=invalid-name`.
- Add an explanation when the symbolic name does not make the reason clear. Google-specific
  warnings start with `g-`.
- `pylint --list-msgs` lists messages; `pylint --help-msg=invalid-name` explains one.
- Use `pylint: disable`, not the deprecated `disable-msg`.
- For an unused argument, prefer `del` at the top of the function with a comment:
  `del beans, eggs  # Unused by vikings.` Naming it `_` or `unused_x`, or assigning to `_`, is
  allowed but no longer encouraged: it breaks keyword callers and does not enforce non-use.

## Imports (2.2) and packages (2.3)

- Import packages and modules only, not individual types, classes or functions.
  - `import x` for packages and modules.
  - `from x import y` where `x` is the package prefix and `y` the bare module name.
  - `from x import y as z` only if two modules are called `y`; `y` clashes with a top-level name
    here or with a common public parameter name (`features`); `y` is inconveniently long; or `y`
    is too generic in context (`options as fs_options`).
  - `import y as z` only for a standard abbreviation (`import numpy as np`).
- Exempt: symbols from `typing`, `collections.abc` and `typing_extensions`.
- No relative imports, even inside one package.
- New code imports every module by its full package name. Never assume the main program's
  directory is on `sys.path`: bare `import jodie` means a top-level or third-party `jodie`.

```python
from sound.effects import echo
echo.EchoFilter(input, output, delay=0.7, atten=4)
```

## Exceptions (2.4)

Allowed, with conditions:

- Use built-in classes where they fit: `ValueError` for a violated precondition.
- Do not use `assert` for conditionals or precondition checks. Litmus test: deleting the assert
  must not break the code; asserts are not guaranteed to run. In pytest tests `assert` is fine.
- Custom exceptions inherit from an existing exception class, end in `Error`, and do not repeat
  the module (`foo.FooError` is wrong).
- Never `except:`, or catch `Exception` or `StandardError`, unless you re-raise, or you are at an
  isolation point that records and suppresses (such as the outermost block of a thread). A bare
  `except:` also catches `sys.exit()`, Ctrl+C, test failures and misspelled names.
- Keep the `try` body as small as possible, so unexpected errors are not hidden.
- Use `finally` for code that must run either way, such as cleanup.

```python
if minimum < 1024:
    raise ValueError(f'Min. port must be at least 1024, not {minimum}.')
port = self._find_next_open_port(minimum)
if port is None:
    raise ConnectionError(f'No port at or above {minimum}.')
assert port >= minimum  # Nothing depends on this.
```

## Mutable global state (2.5)

- Avoid it: it breaks encapsulation (one global connection cannot serve two databases) and can
  change behaviour at import.
- If truly warranted: declare at module level or as a class attribute, prefix `_`, expose only
  through public functions or class methods, and explain why in a comment or linked doc.
- Module-level constants are encouraged: `_MAX_COUNT = 3`, `FAVORITE_COLOR = 'blue'`.

## Nested functions and classes (2.6)

- Inner classes are fine. Nested functions or classes are fine when they close over a local value
  other than `self` or `cls`.
- Do not nest just to hide something: use a module-level `_name` that tests can reach.

## Comprehensions and generator expressions (2.7)

- For simple cases. Multiple `for` clauses or filter expressions are not permitted. Readability
  beats brevity; use nested loops instead.

```python
names = {user.name for user in users if user is not None}  # yes
pairs = [(x, y) for x in xs for y in ys if x * y > 10]     # no
```

## Default iterators and operators (2.8)

- Use `for key in adict`, `if obj in alist`, `for line in afile`, `for k, v in adict.items()`,
  not `adict.keys()` or `afile.readlines()`.
- Do not mutate a container while iterating over it.

## Generators (2.9)

- Fine. Docstrings use `Yields:`, not `Returns:`.
- If a generator holds an expensive resource, force its cleanup, for example by wrapping it in a
  context manager (see PEP 533). Its locals live until it is exhausted or collected.

## Lambdas (2.10)

- Allowed for one-liners. If it spans lines or passes 60-80 characters, a nested function may be
  better.
- Prefer a generator expression to `map()`/`filter()` with a lambda.
- Prefer `operator.mul` and friends to a lambda for common operations.

## Conditional expressions (2.11)

- For simple cases. Each of the true expression, the `if` condition and the `else` expression
  must fit on one line; otherwise write an `if` statement.

## Default argument values (2.12)

- Fine, but never a mutable object, or a value computed once that should be fresh (defaults are
  evaluated at module load).
- Bad: `b=[]`, `b: Mapping = {}`, `b=time.time()`, `b=_FOO.value` (flags not parsed yet).
- Good: `b=None` then `if b is None: b = []`, or an immutable `b: Sequence = ()`.

## Properties (2.13)

- Allowed only when necessary, for trivial computation or logic, and only if access stays cheap
  and unsurprising, like an ordinary attribute. Otherwise follow the accessor rules (3.15).
- A property that just gets and sets a private attribute is not allowed: make it public.
  Controlling access or deriving a simple value is fine.
- Use `@property`; hand-written descriptors are a power feature.
- Do not use a property for a computation a subclass might override or extend.

## True/False evaluations (2.14)

- Use implicit false where possible: `if not users:`.
- Always `is None` / `is not None` for None checks: another value may be falsy. So not
  `x = x or []`.
- Never compare a boolean with `== False`; use `not x`. To separate False from None:
  `if not x and x is not None:`.
- Sequences: `if seq:`, not `if len(seq):`.
- Integers: implicit false risks treating None as 0. Comparing a known integer (not a `len()`
  result) with `0` is fine: `if i % 10 == 0:`.
- `'0'` (the string) is true. NumPy arrays may raise; test `.size`.

## Lexical scoping (2.16)

- Fine to use (closures). Remember that assigning a name anywhere in a function makes it local
  throughout that function, so a nested function can see a later loop variable instead of the
  module-level one.

## Decorators (2.17)

- Use judiciously, when there is a clear advantage. Same import and naming rules as functions.
- The decorator's docstring says it is a decorator. Unit-test decorators.
- No external dependencies (files, sockets, databases) in the decorator itself: it runs at
  import. Valid arguments should always succeed, as far as possible.
- Never `staticmethod` unless an existing library's API forces it: write a module function.
- `classmethod` only for named constructors, or class-specific routines that modify necessary
  global state such as a process-wide cache.

## Threading (2.18)

- Do not rely on the atomicity of built-in types, or of variable assignment.
- Prefer `queue.Queue` to pass data between threads; otherwise `threading` locking primitives,
  preferring `threading.Condition` to lower-level locks.

## Power features (2.19)

- Avoid: custom metaclasses, bytecode access, on-the-fly compilation, dynamic inheritance,
  object reparenting, import hacks, reflection such as some `getattr()` uses, modifying system
  internals, `__del__` cleanup.
- Standard library features that use them internally are fine (`abc.ABCMeta`, `dataclasses`,
  `enum`).

## `from __future__` imports (2.20)

- Encouraged, to use newer syntax early. Remove once every target version has the behaviour, but
  not before you are sure; keeping one stops later edits relying on old behaviour.
- For code that may run on versions as old as 3.5: `from __future__ import generator_stop`.

## Type analysis (2.21)

- Strongly encouraged: enable type checking when updating code. New or changed public APIs get
  annotations and are checked in the build.
- Annotations may be in `.pyi` stubs for third-party or extension modules.
- If type checking cannot be adopted yet, record why in a TODO or linked bug in the BUILD file or
  the code.
