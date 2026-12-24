#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Report inline scripts in GitHub Actions workflows and composite actions.

Usage:
  uv run check_inline_run.py [repository]     (default: current directory)

A `run:` value passes when it is one simple command. It fails when it spans
several lines or uses shell control operators. A comment `# inline-ok: reason`
on the line above the step or its `run:` key allows it. Read-only. Exits 1 on
any finding, 2 if there is nothing to check.
"""
import argparse
import re
import sys
from pathlib import Path

import yaml

CONTROL = re.compile(r"&&|\|\||[;|`]|\$\(|(^|\s)(if|for|while|case)\s")
EXPRESSION = re.compile(r"\$\{\{.*?\}\}")
ALLOW = "# inline-ok:"


def run_nodes(node, step=None):
    """Yield (step mapping, run key, run value) for every step with `run:`."""
    if isinstance(node, yaml.MappingNode):
        for key, value in node.value:
            if key.value == "run" and step is node and isinstance(value, yaml.ScalarNode):
                yield node, key, value
            yield from run_nodes(value, step)
    elif isinstance(node, yaml.SequenceNode):
        for item in node.value:
            yield from run_nodes(item, item)


def is_inline_script(command):
    command = EXPRESSION.sub("", command.strip()).replace("\\\n", " ")
    return "\n" in command or bool(CONTROL.search(command))


def check(path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    for step, key, value in run_nodes(yaml.compose(text, Loader=yaml.SafeLoader)):
        above = [lines[mark.start_mark.line - 1] for mark in (step, key) if mark.start_mark.line]
        if is_inline_script(value.value) and not any(line.strip().startswith(ALLOW) for line in above):
            yield key.start_mark.line + 1


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repository", nargs="?", default=".", type=Path)
    root = parser.parse_args().repository
    paths = sorted(
        path
        for pattern in (".github/workflows/*.y*ml", ".github/actions/**/action.y*ml", "action.y*ml")
        for path in root.glob(pattern)
    )
    if not paths:
        print(f"no workflows or actions found under {root}", file=sys.stderr)
        return 2
    findings = [f"{path.relative_to(root)}:{line}: inline script" for path in paths for line in check(path)]
    print("\n".join(findings) or f"no inline scripts in {len(paths)} file(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
