#!/usr/bin/env bash
# Compile the actual guide excerpts with small local domain types.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
refs="$here/../skills/go-development/references"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp "$here"/fixtures/go.{mod,sum} "$work/"
cp "$here/fixtures/examples_test.go.in" "$work/examples_test.go"
cd "$work"
snippet() {
  awk -v heading="$2" '
    $0 == heading { found = 1 }
    found && /^```go$/ { body = 1; next }
    body && /^```$/ { exit }
    body { print }
  ' "$refs/$1.md"
}
{
  echo 'package examples'
  echo 'import ("context"; "sync"; "fmt"; "golang.org/x/sync/errgroup")'
  echo 'type Order struct{ID string}; type Job int'
  snippet testing '## Fakes, not mocks'
  echo 'func pool(ctx context.Context, input []Job, workers int, handle func(context.Context, Job) error) error {'
  snippet concurrency '## Pipelines and worker pools'
  echo '}'
} > examples.go
GOWORK=off go test -mod=readonly -race -timeout=10s ./...
