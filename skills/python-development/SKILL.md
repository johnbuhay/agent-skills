---
name: python-development
description: Write, review, debug, test, type-check, profile or package Python scripts, CLIs, libraries, HTTP services and cloud automation. Use for Python-specific uv, Ruff, pytest, asyncio, HTTP client and packaging tasks, including a failing .py file or pyproject.toml. Leave chart templates and other languages to their own specialists.
metadata:
  short_description: Design, test and profile Python tools and services.
  category: Engineering
---

# Python development

Start with the nearest project instructions, version constraints, lockfile,
test configuration and a similar implementation. Reuse the project's runner,
formatter and conventions. Consult `software-craftsmanship`<!-- optional-skill -->
when available for broader design tradeoffs. Use `google-python-style`<!-- optional-skill -->
only if available and requested or required by project policy.

Select one mode. For **review**, follow [Review](references/review.md) and
stop after read-only findings. For **diagnosis**, reproduce in a temporary
fixture. For **implementation**, limit edits to the task. For **profiling**,
measure equivalent workloads. For **verification**, inspect the plan first.

1. Establish the expected behavior. For review, stay read-only and lead with
   reproducible defects, file and line, impact and the smallest correction.
   For repairs, reproduce the failure in isolation and add a regression test.
2. Keep CLI parsing, configuration and exit codes at the boundary. Inject
   clocks, transports and subprocess runners. Keep imports free of side effects.
   Prefer functions for stateless behavior, immutable dataclasses for values
   and small protocols where implementations vary.
3. Type public interfaces for the minimum supported interpreter. Use context
   managers for resources. Catch specific exceptions where recovery is possible,
   chain causes and check subprocess exit status. Pass an argument list.
4. Never expose credentials in arguments, logs, exceptions or fixtures. Use
   synthetic data and local fakes. Avoid live account or cluster operations.
5. For authorized implementation or verification, run focused tests, then the project's lint, format check and type checks.
   Report commands, results, skipped checks and residual risk. For performance
   requests, measure the same workload before and after the change.

## Choose the relevant guide

| Task | Read |
|---|---|
| API boundaries, adapters, exceptions and typing | [Design](references/design.md) |
| Single-file uv scripts, packages, Ruff, CI and builds | [Tooling](references/tooling.md) |
| unittest, pytest, property tests or fake HTTP servers | [Testing](references/testing.md) |
| Async cancellation, bounded concurrency or retries | [Concurrency](references/concurrency.md) |
| CPU, memory, startup time or I/O bottlenecks | [Performance](references/performance.md) |
| HTTP services, databases, AWS or Kubernetes clients | [Services](references/services.md) |
| Session handling, secret stores and sync tools | [Integration lessons](references/integration-patterns.md) |

For Python 3.11+ project discovery, run
`python3 -I -B "${CLAUDE_SKILL_DIR}/scripts/verify-python.py" --plan`
from the target directory. Compare the interpreter with the project's
constraints and confirm the detected test framework. When detection is ambiguous,
review the tests before choosing `--runner pytest` or `--runner unittest`.
Use pytest for mixed suites. Use the project's own runner for custom layouts. Only use `--check` or `--test` for trusted,
authorized work in an isolated copy. Configured tools and tests can execute
project code, access the network or write caches. No dependencies are installed
by the verifier. Other clients can resolve the scripts relative to SKILL.md.

For a dependency-free syntax check on a single file, run
`python3 -I -B "${CLAUDE_SKILL_DIR}/scripts/check-syntax.py" path/to/file.py`.
Other clients can resolve `scripts/check-syntax.py` beside this file.
Warnings fail the check. Regular files up to 2 MiB are supported.
The check compiles source in memory with the selected interpreter. It does
not execute the target, resolve imports or replace the test suite.

_Adapted from material created using Anthropic Claude._
