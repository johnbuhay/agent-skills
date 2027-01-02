# Design in Python

How the software-craftsmanship principles map onto Python.

## SOLID, the Python way

| Principle | In Python |
|---|---|
| SRP | One module, one purpose. A class owns one concern. Split when a module needs unrelated imports (`requests` and `jinja2` and `boto3`). |
| OCP | Extend with a new class that satisfies a `Protocol` and register it in one place (`registry.py`). No `if kind == ...` chains across the code. |
| LSP | Implementations honour the protocol's contract: the same exceptions, return types and side effects. Duck typing makes this a discipline, not a compiler check. |
| ISP | Small `Protocol`s with the methods the caller uses (often one). |
| DIP | The domain declares a `Protocol`; adapters implement it; `main` wires them together. |

## Protocols and injection

```python
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Protocol


class PageStore(Protocol):
    def save(self, page: Page) -> str: ...


@dataclass(frozen=True, slots=True)
class Page:
    path: str
    title: str
    body: str


class Publisher:
    def __init__(
        self,
        store: PageStore,
        clock: Callable[[], datetime] = lambda: datetime.now(UTC),
    ) -> None:
        self._store = store
        self._clock = clock

    def publish(self, page: Page) -> str:
        return self._store.save(page)
```

- Declare the `Protocol` where it is consumed. Implementations do not
  inherit from it; structural typing checks them.
- Do not create a protocol until there are two implementations or a test
  needs a seam. Use `abc.ABC` only when you need shared, enforced
  behaviour in a base class, which is rare.
- A callable is often better than a one-method protocol for injection
  (clock, sleep, transport).

## Exceptions

```python
class SyncError(Exception):
    """Base for this tool's errors; main maps it to exit code 1."""


class ConflictError(SyncError):
    def __init__(self, path: str, owner: str) -> None:
        super().__init__(f"{path}: managed by {owner}, not by this tool")
        self.path = path
        self.owner = owner


try:
    resp = transport("GET", url, headers, None)
except OSError as err:
    raise SyncError(f"fetch {url}: {err}") from err
```

- One base error per tool, with specific subclasses that carry data as
  attributes. Callers catch the base at the CLI boundary.
- Translate at boundaries. The HTTP adapter turns a 404 into the domain's
  `NotFoundError`, and the CLI turns `SyncError` into a message and an exit
  code. The domain never sees `requests.HTTPError`.
- Messages are lower case, carry the path or ID, and never carry secrets.
- Use `ExceptionGroup` and `except*` only with `TaskGroup` or when several
  independent failures must all be reported.

## Data

- Use `@dataclass(frozen=True, slots=True)` for values and
  `dataclasses.replace` to derive a changed copy. Use mutable dataclasses
  for builders or accumulators kept local to a function.
- Parse, don't validate. Turn raw dicts (YAML, JSON) into typed objects at
  the boundary, once, with every error reported together. Use pydantic v2
  when the input is untrusted or complex; a small `from_dict` classmethod is
  fine otherwise.
- Use `enum.StrEnum` for string choices that appear in config and output.
- Time is timezone-aware UTC (`datetime.now(UTC)`), injected
  through a clock. Durations are `timedelta` or seconds named `*_s`.
- Use `pathlib.Path` everywhere, and resolve the workspace root from
  `Path(__file__).resolve()`.

## Typing

- Use built-in generics (`list[str]`, `dict[str, int]`) and `X | None`.
  Take abstract types for parameters (`Iterable`, `Mapping`, `Sequence`
  from `collections.abc`) and return concrete ones.
- Use `TypedDict` for JSON shapes you do not own and pass through. Use
  `Literal` for small fixed sets in signatures. Use `NewType` for IDs that
  must not mix (`PageId`, `SpaceId`).
- Use `typing.Self`, `@override` (3.12+) and `Final` where they clarify. Use
  `TYPE_CHECKING` imports to break import cycles caused only by types.
- `Any` is a decision, not a default; comment why.

## Composition and plugins

- No inheritance among application classes. Wrap a collaborator to decorate
  it (logging, retry, caching) behind the same protocol.
- Plugins are classes satisfying a protocol, registered in one dict in
  `registry.py`, and selected by a config key. Adding a plugin touches the
  plugin module and the registry, nothing else.
- Context managers (`contextlib.contextmanager`, `ExitStack`) own setup and
  teardown. `functools.cache` and `cached_property` are for pure, bounded
  computations only.

## Module hygiene

- No side effects at import time: no network, no file writes, no logging
  configuration, no argument parsing. Configure logging in `main`.
- Use `__all__` in packages with a public API. Keep the private parts
  underscored.
- Use absolute imports within a package. A circular import means a missing
  module boundary; extract the shared part.

_Created using Anthropic Claude._
