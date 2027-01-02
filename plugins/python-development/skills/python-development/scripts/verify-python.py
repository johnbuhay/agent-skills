"""Discover Python checks. Run only explicitly selected checks in a trusted project."""

import argparse
import ast
import json
import re
from pathlib import Path
import subprocess
import sys
if sys.version_info < (3, 11):
    raise SystemExit("Project verification needs Python 3.11+")
import tomllib


# Older Python versions return success for an empty unittest suite.
UNITTEST = """
import sys, unittest
suite = unittest.defaultTestLoader.discover("tests")
result = unittest.TextTestRunner().run(suite)
sys.exit(0 if result.testsRun and result.wasSuccessful() else 1)
"""


def pytest_declared(root: Path, project: dict) -> bool:
    groups = project.get("dependency-groups", {})
    package = project.get("project", {})
    extras = package.get("optional-dependencies", {})
    deps = [*package.get("dependencies", [])]
    for group in [*groups.values(), *extras.values()]:
        deps.extend(group)
    poetry = project.get("tool", {}).get("poetry", {})
    deps.extend(poetry.get("dev-dependencies", {}))
    for group in poetry.get("group", {}).values():
        deps.extend(group.get("dependencies", {}))
    for pattern in ("requirements*.txt", "requirements*.in", "requirements/*.txt", "requirements/*.in"):
        for path in root.glob(pattern):
            if path.is_file():
                deps.extend(path.read_text(encoding="utf-8").splitlines())
    for path, section in (("setup.cfg", "tool:pytest"), ("tox.ini", "pytest")):
        config = root / path
        if config.is_file() and f"[{section}]" in config.read_text(encoding="utf-8"):
            return True
    return any(isinstance(dep, str) and re.match(r"^\s*pytest(?:\s|[<>=!~;@\[]|$)", dep, re.I)
               for dep in deps)


def infer_runner(root: Path) -> str | None:
    """Inspect tests without importing them or guessing from a directory alone."""
    unittest_seen = False
    for path in (root / "tests").rglob("*.py"):
        if not (path.name.startswith("test") or path.name.endswith("_test.py")):
            continue
        try:
            tree = ast.parse(path.read_bytes())
        except SyntaxError:
            return None
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test"):
                return None
            if isinstance(node, ast.ClassDef):
                bases = {ast.unparse(base).split(".")[-1] for base in node.bases}
                if bases & {"TestCase", "IsolatedAsyncioTestCase"} and path.name.startswith("test"):
                    unittest_seen = True
                elif node.name.startswith("Test"):
                    return None
    return "unittest" if unittest_seen else None


def discover(root: Path, runner: str | None = None) -> dict:
    config = root / "pyproject.toml"
    project = tomllib.loads(config.read_text(encoding="utf-8")) if config.is_file() else {}
    tools = project.get("tool", {})
    pin = root / ".python-version"
    checks = []
    tests = []
    python = [sys.executable, "-B", "-m"]
    configs = {
        "ruff": ["ruff.toml", ".ruff.toml"],
        "black": [],
        "mypy": ["mypy.ini", ".mypy.ini"],
        "pyright": ["pyrightconfig.json"],
        "pytest": ["pytest.ini", ".pytest.ini", "pytest.toml", ".pytest.toml"],
    }

    def configured(name: str) -> bool:
        return name in tools or any((root / f).is_file() for f in configs[name])

    if configured("ruff"):
        checks.append(python + ["ruff", "check", "--no-fix", "--no-cache", "."])
    if configured("black"):
        checks.append(python + ["black", "--check", "."])
    elif configured("ruff"):
        checks.append(python + ["ruff", "format", "--check", "--no-cache", "."])
    if configured("mypy"):
        checks.append(python + ["mypy", "--no-incremental", "."])
    if configured("pyright"):
        checks.append(["pyright"])
    if not runner:
        runner = "pytest" if configured("pytest") or pytest_declared(root, project) else infer_runner(root)
    if runner == "pytest":
        tests.append(python + ["pytest", "-p", "no:cacheprovider"])
    elif runner == "unittest":
        tests.append([sys.executable, "-B", "-c", UNITTEST])
    return {
        "runner": runner,
        "interpreter": sys.version.split()[0],
        "requires_python": project.get("project", {}).get("requires-python"),
        "python_version": pin.read_text().strip() if pin.is_file() else None,
        "dependencies": sorted(p.name for pattern in ("uv.lock", "poetry.lock", "requirements*.txt")
                               for p in root.glob(pattern) if p.is_file()),
        "backend": project.get("build-system", {}).get("build-backend"),
        "layout": "src" if (root / "src").is_dir() else "flat",
        "check": checks,
        "test": tests,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    for name in ("plan", "check", "test"):
        mode.add_argument("--" + name, action="store_const", dest="mode", const=name)
    parser.add_argument("--runner", choices=("pytest", "unittest"), help="Explicit test runner")
    args = parser.parse_args()
    try:
        plan = discover(Path.cwd(), args.runner)
    except (OSError, ValueError, TypeError, AttributeError):
        parser.error("Cannot read Python project configuration")
    print(json.dumps(plan, indent=2), flush=True)
    if args.mode in (None, "plan"):
        return 0
    if args.mode == "test" and not plan["runner"]:
        parser.error("Unknown or ambiguous test framework. Specify --runner pytest or --runner unittest.")
    if not plan[args.mode]:
        parser.error("No matching checks discovered. Inspect the project's own runner.")
    for command in plan[args.mode]:
        try:
            result = subprocess.run(command, check=False, timeout=300)
        except (OSError, subprocess.TimeoutExpired):
            parser.error("Check unavailable or timed out")
        if result.returncode:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
