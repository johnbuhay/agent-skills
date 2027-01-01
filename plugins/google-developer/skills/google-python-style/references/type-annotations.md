# Type annotations (guide section 3.19)

Restated from the Google Python Style Guide. Newer syntax is in
[modern-practice.md](modern-practice.md).

## Contents

General rules, line breaking, forward references, defaults, None, aliases, ignores, variables,
tuples and lists, type variables, strings, typing imports, conditional imports, cycles, generics.

## General rules

- `self` and `cls` usually need no annotation; use `Self` when the type information matters.
  `__init__` needs no return annotation.
- Use `Any` for a type that should not be expressed.
- Not every function needs annotations. At least annotate public APIs; also code prone to type
  errors, hard to understand, or stable in its types.

## Line breaking

- Follow the indentation rules. Long signatures usually go one parameter per line; a trailing
  comma after the last puts the return type on its own line, with `)` aligned with `def`.
- Break between parameters, not between a name and its type. Keep sub-types whole where possible.
- Return type on the last parameter's line is acceptable. Do not align parameters under the `(`
  with the `)` on a separate line.
- If one name and type is too long, use an alias; last resort, break after the colon and indent 4.

```python
def my_method(
    self,
    other_arg: MyLongType | None,
) -> tuple[MyLongType1, MyLongType1]:
    ...
```

## Forward references and defaults

- For a class used before it is defined, use `from __future__ import annotations` or a quoted
  name.
- Spaces around `=` only when a parameter has both annotation and default: `a: int = 0`.

## None

- If a value can be None, declare it: `X | None` (recommended for 3.10+), or the older
  `Optional`/`Union`.
- No implicit Optional (`a: str = None`).

## Type aliases

- CapWords; `_Private` if module-only.
- Prefer a `type` statement in new code (no import, lazy forward references, scoped parameters);
  `_Name: TypeAlias = ...` is the legacy form. Never a bare assignment.
- `isinstance` with a `type` alias needs `Alias.__value__`.
- Do not use aliases to get around the no-symbol-import rule. A `_ShortName` alias for an
  inconveniently long name is acceptable if it does not appear in the module's public API.

```python
type _LossAndGradient = tuple[tf.Tensor, tf.Tensor]
type ComplexMap[K] = Mapping[K, _LossAndGradient]
```

## Ignoring and declaring types

- `# type: ignore` disables checking on a line; pyrefly allows a specific code:
  `# pyrefly: ignore[attribute-error]`.
- When an internal variable's type is hard to infer, use `a: Foo = make()`. Add no new
  `# type: Foo` comments.

## Tuples and lists

- `list[int]` holds one type; `tuple[int, ...]` is a repeated type; `tuple[int, str, float]` a
  fixed shape, common for returns.

## Type variables

- Use `TypeVar` and `ParamSpec` for generics; they may be constrained.
- Descriptive names, except when both unexported and unconstrained: `_T`, `_P` are fine; `T`,
  `P`, `_T = TypeVar("_T", int, str)` and `_F = TypeVar("_F", bound=Callable)` are not.
- The guide suggests `AnyStr` for arguments and returns that must all be `str` or all `bytes`
  (deprecated since 3.13; see modern-practice).

## Strings

- `str` for text, `bytes` for binary. No `typing.Text` in new code.

## Imports for typing

- Import `typing` and `collections.abc` symbols directly, several per line. Treat those names like
  keywords: do not define your own; on a clash use `from typing import Any as AnyType`.
- In signatures prefer abstract containers (`collections.abc.Sequence`) to `list`. For concrete
  types use built-ins (`tuple`), not `typing.Tuple`.

## Conditional imports

- Exceptional and discouraged: prefer refactoring to top-level imports.
- Only for imports needed solely by annotations that must be avoided at runtime:
  `if typing.TYPE_CHECKING:`, placed right after normal imports, sorted, with no blank lines,
  containing only typing-only entities (aliases included). Reference the types as strings.

## Circular dependencies

- A cycle caused by typing is a smell; refactor. Otherwise replace the cyclic module with an
  alias `some_mod = Any  # some_mod.py imports this module.`, separated from the imports by one
  line, and annotate `"some_mod.SomeType"`.

## Generics

- Prefer to give type parameters; bare `Sequence` means `Sequence[Any]`. If `Any` is really right, write
  it, but a type variable is often better:
  `def get_names(ids: Sequence[_T]) -> Mapping[_T, str]`.
