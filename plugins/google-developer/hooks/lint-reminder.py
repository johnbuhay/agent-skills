#!/usr/bin/env python3
"""PostToolUse hook: after an Edit/Write, remind the agent which lint/format
command the matching google-developer skill documents for that file type.
Reads the hook event JSON from stdin; always exits 0 (never blocks)."""

import json
import os
import sys

# (skill, command) keyed by lowercase file extension. Commands are copied
# verbatim from each skill's own "finish by running" guidance.
BY_EXTENSION = {
    ".sh": ("google-shell-style", "bash -n {f} && shellcheck {f} && shfmt -d -i 2 -ci -bn {f}"),
    ".bash": ("google-shell-style", "bash -n {f} && shellcheck {f} && shfmt -d -i 2 -ci -bn {f}"),
    ".py": ("google-python-style", "pylint {f}; Pyink or Black; Ruff; a type checker"),
    ".go": ("google-go-style", "gofmt -l {f}, go vet ./..., go test ./..."),
    ".cc": ("google-cpp-style", "clang-format {f} && clang-tidy {f} && cpplint {f}"),
    ".cpp": ("google-cpp-style", "clang-format {f} && clang-tidy {f} && cpplint {f}"),
    ".cxx": ("google-cpp-style", "clang-format {f} && clang-tidy {f} && cpplint {f}"),
    ".h": ("google-cpp-style", "clang-format {f} && clang-tidy {f} && cpplint {f} (or google-objc-style if this header is Objective-C)"),
    ".hpp": ("google-cpp-style", "clang-format {f} && clang-tidy {f} && cpplint {f}"),
    ".m": ("google-objc-style", "clang-format {f} on changed lines; clang-tidy {f} if installed"),
    ".mm": ("google-objc-style", "clang-format {f} on changed lines; clang-tidy {f} if installed"),
    ".rs": ("google-rust-style", "cargo fmt --check && cargo clippy --all-targets -- -D warnings"),
    ".ts": ("google-typescript-style", "tsc --noEmit, eslint {f}, prettier --check {f}"),
    ".tsx": ("google-typescript-style", "tsc --noEmit, eslint {f}, prettier --check {f}"),
    ".html": ("google-html-css-style", "prettier --check {f}; stylelint if it has embedded CSS; an HTML validator"),
    ".css": ("google-html-css-style", "stylelint {f} && prettier --check {f}"),
    ".scss": ("google-html-css-style", "stylelint {f} && prettier --check {f}"),
    ".md": ("google-markdown-style", "markdownlint-cli2 {f} and a link check if installed"),
    ".xml": ("google-xml-style", "validate against its RELAX NG schema (jing or an equivalent validator)"),
    ".xsd": ("google-xml-style", "validate the schema itself parses and matches its samples"),
    ".rng": ("google-xml-style", "validate with jing or an equivalent RELAX NG validator"),
    ".rnc": ("google-xml-style", "validate with jing or an equivalent RELAX NG validator"),
    ".tf": ("google-terraform-style", "terraform fmt -check -recursive && terraform validate"),
    ".yaml": ("x-yaml-style", "yamllint {f} (or the repo's own yamllint/Prettier config)"),
    ".yml": ("x-yaml-style", "yamllint {f} (or the repo's own yamllint/Prettier config)"),
}

# Filenames (or suffixes) matched before falling back to extension.
BY_NAME = {
    "makefile": ("x-makefile-style", "make -n <target>, run the target twice, and shellcheck any embedded scripts"),
}
BY_SUFFIX = {
    ".mk": ("x-makefile-style", "make -n <target>, run the target twice, and shellcheck any embedded scripts"),
    ".hcl": ("x-terragrunt-style", "terragrunt hclfmt --terragrunt-check && terragrunt validate-inputs"),
}


def lookup(path: str):
    name = os.path.basename(path).lower()
    if name in BY_NAME:
        return BY_NAME[name]
    for suffix, entry in BY_SUFFIX.items():
        if name.endswith(suffix):
            return entry
    ext = os.path.splitext(name)[1]
    return BY_EXTENSION.get(ext)


def main() -> None:
    try:
        event = json.load(sys.stdin)
    except (ValueError, OSError):
        sys.exit(0)

    path = (event.get("tool_input") or {}).get("file_path")
    if not path:
        sys.exit(0)

    entry = lookup(path)
    if entry is None:
        sys.exit(0)

    skill, command = entry
    message = (
        f"Lint reminder ({skill}): after editing {path}, run "
        f"{command.format(f=path)}. Say which of these you could not run."
    )
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": message,
        }
    }))
    sys.exit(0)


if __name__ == "__main__":
    main()
