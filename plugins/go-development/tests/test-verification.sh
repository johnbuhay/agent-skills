#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
verify="$here/../skills/go-development/scripts/verify-go.sh"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
export GOWORK=off
expect_failure() {
  if "$verify" >log 2>&1; then
    echo "Expected rejection: $1" >&2
    exit 1
  fi
  grep -Fq "$1" log || { cat log >&2; exit 1; }
}
expect_failure go.mod
printf 'module example.org/check\n\ngo 1.22\n' >go.mod
echo 'package check;func Answer()int{return 42}' >check.go
cp check.go original
expect_failure check.go
cmp original check.go
gofmt -w check.go
"$verify"
echo 'package check' >check_test.go
echo 'import "testing"' >>check_test.go
echo 'func TestFailure(t *testing.T) { t.Fatal("fixture failure") }' >>check_test.go
gofmt -w check_test.go
expect_failure 'fixture failure'
echo 'package check; func broken(' >check.go
expect_failure check.go
echo 'Go verification fixtures passed'
