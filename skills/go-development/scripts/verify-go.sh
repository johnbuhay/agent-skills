#!/usr/bin/env bash
# Fallback for a single module when the repository has no check target.
set -euo pipefail
if [[ ! -f go.mod ]]; then
  echo 'Run from a module directory containing go.mod.' >&2
  exit 2
fi
unformatted=$(gofmt -l .)
if [[ -n "$unformatted" ]]; then
  printf 'Unformatted files:\n%s\n' "$unformatted" >&2
  exit 1
fi
go vet -mod=readonly ./...
go test -mod=readonly -race -cover ./...
