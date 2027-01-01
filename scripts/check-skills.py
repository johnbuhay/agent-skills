#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Check SKILL.md files against https://agentskills.io/specification.

Usage:
  uv run scripts/check-skills.py [SKILL.md ...]

With no arguments, checks every skills/*/SKILL.md and plugins/*/skills/*/SKILL.md
in this repository. Only reads files. Exits 1 if any skill has a problem.

Looser in one way: skills under plugins/ may set argument-hint, a Claude Code
field that is not in the specification.

Stricter than the specification in one way: names must be ASCII, as
build-discovery-index.mjs requires. The 500-line limit is a recommendation in
the specification and is enforced here. This is not the official skills-ref
validator.
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
# Claude Code extensions, accepted only for plugin skills.
CLAUDE_FIELDS = {"argument-hint"}
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
ROOT = Path(__file__).resolve().parents[1]


def text_of_length(value, limit):
    return isinstance(value, str) and 0 < len(value.strip()) and len(value) <= limit


def check(path):
    """Return the problems found in one SKILL.md."""
    if not path.is_file():
        return ["file not found"]
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not match:
        return ["missing frontmatter"]
    try:
        front = yaml.safe_load(match.group(1))
    except yaml.YAMLError as error:
        return [f"invalid YAML: {' '.join(str(error).split())}"]
    if not isinstance(front, dict):
        return ["frontmatter is not a mapping"]

    problems = []
    in_plugin = path.resolve().is_relative_to(ROOT / "plugins")
    allowed = FIELDS | CLAUDE_FIELDS if in_plugin else FIELDS
    unknown = sorted(str(key) for key in set(front) - allowed)
    if unknown:
        problems.append(f"fields not in the specification: {', '.join(unknown)}")

    name = front.get("name")
    if not isinstance(name, str) or len(name) > 64 or not NAME.fullmatch(name):
        problems.append(f"invalid name: {name!r}")
    elif name != path.resolve().parent.name:
        problems.append("name does not match its directory")

    if not text_of_length(front.get("description"), 1024):
        problems.append("description must be 1-1024 characters")
    if "compatibility" in front and not text_of_length(front["compatibility"], 500):
        problems.append("compatibility must be 1-500 characters")
    for field in ("license", "allowed-tools", "argument-hint"):
        if field in front and not isinstance(front[field], str):
            problems.append(f"{field} must be a string")

    metadata = front.get("metadata", {})
    if not isinstance(metadata, dict) or not all(
        isinstance(item, str) for pair in metadata.items() for item in pair
    ):
        problems.append("metadata must map strings to strings")

    lines = len(text.splitlines())
    if lines > 500:
        problems.append(f"{lines} lines; keep SKILL.md under 500")

    for link in re.findall(r"\]\(([^)#:\s]+)(?:#[^)]*)?\)", text):
        if not (path.parent / link).exists():
            problems.append(f"missing linked file: {link}")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="*", type=Path, metavar="SKILL.md")
    paths = parser.parse_args().paths or sorted([*ROOT.glob("skills/*/SKILL.md"), *ROOT.glob("plugins/*/skills/*/SKILL.md")])
    if not paths:
        print("no SKILL.md files found", file=sys.stderr)
        return 1

    failed = 0
    for path in paths:
        problems = check(path)
        failed += bool(problems)
        print(f"{path.resolve().parent.name}: {'; '.join(problems) or 'OK'}")
    print(f"{len(paths)} checked, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
