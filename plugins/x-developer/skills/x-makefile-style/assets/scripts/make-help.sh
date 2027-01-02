#!/bin/bash
#
# Print each target that has a "## description" comment in the given Makefiles.
# Usage: make-help.sh MAKEFILE...

set -euo pipefail

main() {
  if (( $# == 0 )); then
    echo "usage: ${0##*/} MAKEFILE..." >&2
    return 2
  fi
  awk -F ':.*## ' '/^[A-Za-z0-9_.-]+:.*## / { printf "  %-12s %s\n", $1, $2 }' "$@"
}

main "$@"
