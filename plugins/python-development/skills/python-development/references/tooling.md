# Tooling: uv, packaging, lint, types, CI, containers

## uv scripts (workspace tools)

```python
#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml", "requests>=2.31"]
# ///
"""One-line summary.

  tool.py list            what it does
  tool.py apply [--yes]   dry run unless --yes
"""
```

- Run `chmod +x`. Users run `./scripts/tool.py` directly. `uv add --script
  scripts/tool.py <dep>` edits the block.
- Pin lower bounds for APIs you rely on (`requests>=2.31`), not exact
  versions. Run `uv lock --script scripts/tool.py` when reproducibility
  matters.
- System `python3` lacks these dependencies. Run tests through `uv run
  --with ...` or the tool's `--selftest`.

## uv projects (packages and services)

- `uv init --package <name>` creates the `src/` layout, then `uv add <dep>`
  and `uv add --dev pytest ruff mypy`. Commit `uv.lock`.
- `uv run pytest` and `uv run <entry-point>`. `uv sync --locked` in CI fails
  if the lock is stale.
- Match the supported interpreter range in `requires-python` and CI.
  Pin a development interpreter separately where appropriate.

## pyproject.toml essentials

```toml
[project]
name = "example"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["httpx>=0.27", "pydantic>=2.7"]

[project.scripts]
example = "example.cli:main"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.ruff]
line-length = 79
target-version = "py312"

[tool.ruff.lint]
select = ["E", "W", "F", "N", "B", "UP", "SIM", "I", "RUF", "PTH", "S", "PL"]
ignore = ["PLR2004"]  # magic numbers: too noisy in tests

[tool.ruff.lint.per-file-ignores]
"tests/**" = ["S101"]  # assert is how pytest works

[tool.mypy]
strict = true
warn_unreachable = true

[tool.pytest.ini_options]
addopts = "-q --strict-markers"
testpaths = ["tests"]
```

- Follow existing Ruff settings. Run `ruff check` and `ruff format --check`.
- Fix findings rather than suppressing them. A `# noqa: <code>` or
  `# type: ignore[<code>]` needs the specific code and a reason.

## Type checking

- Use `mypy --strict` (or `pyright` in strict mode) on packages. Start new
  code strict. For existing code, enable it per module and ratchet.
- Add stubs for untyped dependencies (`types-PyYAML`, `types-requests`,
  `boto3-stubs`).
- Apply the project type policy to scripts as well.

## Supply chain

- `uvx pip-audit` (on a project, or on `uv export` output) when
  dependencies change.
- Prefer well-maintained, widely used packages. Check the release history
  and maintainers before adding one.
- Never `curl | python`. Never install from an untrusted index.

## CI (GitHub Actions)

- Use `astral-sh/setup-uv` (pinned by SHA) with caching, then
  `uv sync --locked`, `uv run ruff format --check .`,
  `uv run ruff check .`, `uv run mypy src`, and `uv run pytest`.
- Use a matrix only over the Python versions you claim to support. Lint
  workflows with the project’s pinned actionlint when available.

## Containers

```dockerfile
FROM python:3.12-slim AS build
COPY --from=ghcr.io/astral-sh/uv:<version> /uv /bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --no-dev --no-install-project
COPY src ./src
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --no-dev

FROM python:3.12-slim
COPY --from=build /app /app
ENV PATH="/app/.venv/bin:$PATH" PYTHONUNBUFFERED=1
USER 65532:65532
ENTRYPOINT ["example"]
```

- Use the same base for build and runtime (the venv links the interpreter).
  Run as non-root. Pin the base image by digest in production.

## Releases

- For libraries, review versioning and changelogs. Build with the project
  backend and inspect artifacts. Publishing requires explicit approval.

## Editor

- Use VS Code with the Python, Pylance (or basedpyright) and Ruff
  extensions. Format on save with ruff so it matches CI.

_Created using Anthropic Claude._
