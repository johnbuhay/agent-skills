"""Discover Python checks. Run only explicitly selected checks in a trusted project."""

import argparse
import json
import re
from pathlib import Path
import subprocess
import sys
if sys.version_info < (3, 11):
    raise SystemExit("Project verification needs Python 3.11+")
import tomllib


def discover(root: Path) -> dict:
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
        "pytest": ["pytest.ini", ".pytest.ini"],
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
    if configured("pytest") or any(
        re.match(r"^pytest(?:\s|[<>=!~;\[]|$)", dep, re.I)
        for dep in project.get("dependency-groups", {}).get("dev", [])
        if isinstance(dep, str)
    ):
        tests.append(python + ["pytest", "-p", "no:cacheprovider"])
    elif (root / "tests").is_dir():
        tests.append(python + ["unittest", "discover", "-s", "tests"])
    return {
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
    args = parser.parse_args()
    try:
        plan = discover(Path.cwd())
    except (OSError, ValueError, TypeError, AttributeError):
        parser.error("Cannot read Python project configuration")
    print(json.dumps(plan, indent=2), flush=True)
    if args.mode in (None, "plan"):
        return 0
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
