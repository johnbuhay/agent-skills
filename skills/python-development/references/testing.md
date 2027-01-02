# Testing Python

TDD with fakes you own. Follow the existing test runner. For small tools, unittest needs no extra dependencies.

## unittest

```python
import unittest


class ParseDurationTest(unittest.TestCase):
    def test_cases(self) -> None:
        cases = [
            ("minutes", "5m", 300),
            ("seconds", "45s", 45),
        ]
        for name, text, want in cases:
            with self.subTest(name):
                self.assertEqual(parse_duration(text), want)

    def test_empty_is_an_error(self) -> None:
        with self.assertRaises(DurationError):
            parse_duration("")
```

- Table-driven tests use `subTest`. Put temp dirs in `setUp` with
  `self.addCleanup` (`tempfile.TemporaryDirectory`), and patch environment
  variables with `unittest.mock.patch.dict(os.environ, ...)`.
- Discover with
  `python -m unittest discover -s scripts/tests -t scripts`, or run the
  tool's `--selftest`.

## pytest (packages and services)

```python
import pytest


@pytest.mark.parametrize(
    ("text", "want"), [("5m", 300), ("45s", 45)], ids=["minutes", "seconds"]
)
def test_parse_duration(text: str, want: int) -> None:
    assert parse_duration(text) == want
```

- Use fixtures for collaborators and `tmp_path`, `monkeypatch` and `caplog`
  from the built-ins. Keep fixtures in `conftest.py` near the tests that use
  them.
- Run `pytest -q --strict-markers` and `-p no:randomly` only when you are
  debugging order.

## Fakes over mocks

- A fake implements the protocol with in-memory state:

```python
class FakeStore:
    def __init__(self) -> None:
        self.pages: dict[str, Page] = {}

    def save(self, page: Page) -> str:
        self.pages[page.path] = page
        return page.path
```

- Assert on state and outputs, not on call sequences. Use `unittest.mock`
  for a seam you cannot inject, and always with `autospec=True` so a
  renamed method fails the test.
- HTTP has two levels:
  - Transport injection: an in-memory fake of the whole service, which can
    count calls (for example, to prove that no change means zero calls).
  - A real local `http.server.ThreadingHTTPServer` on port 0, when
    redirects, cookies and state machines must be exercised end to end
    in a temporary fixture. `respx` (httpx) and
    `responses` (requests) are acceptable in repos that already use them.
- Inject time and sleep, never `time.sleep` in a test. `freezegun` and
  `time-machine` exist, but injection is cleaner.
- Use `subprocess`: inject a runner callable, and fake its results. For the
  macOS `security` CLI, use a throwaway keychain, never the login keychain.

## Golden files

- For rendered output (Markdown, HTML, CLI tables), compare against
  `tests/testdata/<name>.golden`. Regenerate with an env flag
  (`UPDATE_GOLDEN=1`) and review the diff.

## Property and integration tests

- `hypothesis` for parsers, serialisers and round-trips
  (`decode(encode(x)) == x`).
- Run real dependencies with `testcontainers` (Postgres, LocalStack) or
  docker compose in CI, marked so the fast suite skips them
  (`@pytest.mark.integration`, or `unittest.skipUnless(os.environ.get(...))`).
- Never point tests at shared or production accounts, clusters, Confluence
  spaces or keychains.

## Discipline

- Write a regression test first for every bug, then fix it.
- Keep the unit suite fast (seconds) so it runs after every change.
  Flaky tests are bugs.
- Use coverage (`coverage run -m unittest discover ...`, or `pytest-cov`)
  to find untested branches that matter, not to hit a number.
- An optional-dependency test module raises `unittest.SkipTest` on
  ImportError.

_Created using Anthropic Claude._
