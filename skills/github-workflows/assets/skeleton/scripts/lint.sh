#!/usr/bin/env bash
# Run shellcheck over the repository's shell scripts. Read-only.
# Usage: scripts/lint.sh [file ...]   (default: scripts/*.sh)
set -euo pipefail

if ! command -v shellcheck >/dev/null; then
  echo "shellcheck is not installed (mise install, or brew install shellcheck)" >&2
  exit 1
fi

if [ "$#" -eq 0 ]; then
  set -- "$(dirname "$0")"/*.sh
fi
shellcheck "$@"
echo "shellcheck passed: $# file(s)"
