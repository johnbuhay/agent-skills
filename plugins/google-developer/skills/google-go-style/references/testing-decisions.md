# Decisions: tests (normative, not canonical)

From [Go Style Decisions](https://google.github.io/styleguide/go/decisions). More advice, not
normative, is in [bp-testing.md](bp-testing.md).

## Contents

Failure messages · Assertion libraries · Comparisons · Keep going · Error semantics · Subtests ·
Table-driven tests · Helpers · Test package · Framework · Non-decisions

## Failure messages

A failure should be diagnosable without reading the test: what failed, with which inputs, what
happened and what was expected.

- **Name the function:** `YourFunc(%v) = %v, want %v`, not `got %v, want %v` (in most tests).
- **Give the inputs** if short. If large or opaque, give the case a name describing it and print
  it.
- **Got before want,** using those words.
- **Level of detail:** for repeated calls say which failed and any relevant state; for large
  structs print the important parts without hiding too much; setup failures need less
  (`Setup: ... %v`).
- `%q` for strings and `%+v` for small structs often help. Make a test fail on purpose while
  developing and read the message.

## Assertion libraries

Do not create them. They stop early or drop useful information, fragment the ecosystem and add a
second language. Use Go with `cmp` and `fmt`. A domain-specific helper returns a value or error
for the test to report; it does not take `*testing.T` and fail.

## Comparisons

- **Whole values:** build the expected struct, slice or map and compare deeply, not field by
  field, unless irrelevant fields would obscure intent. Use `cmpopts` for approximate or partial
  equality or uncomparable fields. Compare multiple return values individually.
- **Stable results:** do not depend on output stability of packages you do not own (the bytes of
  `json.Marshal`, say); parse and compare meaning.
- Prefer `cmp.Equal` and `cmp.Diff` in new code; protobufs need `protocmp.Transform()`. Older
  code may keep `pretty` for consistency (it treats look-alikes as equal; not for protobufs).
  Do not use `reflect.DeepEqual`, and update code that does.
- `cmp` is for tests; it may panic, so not for production.
- **Diffs** for large output, with a key and a newline before it. For
  `cmp.Diff(want, got)` write `(-want +got):\n%s`; if you pass `(got, want)`, write
  `(-got +want)`.

## Keep going

Report as many failures as possible in one run: prefer `t.Error` for mismatches, one per
property. Use `t.Fatal` when later checks would be meaningless or misleading (a setup error, or
decoding wrongly encoded output). In tables, consider subtests and `t.Fatal` inside them.

## Test error semantics

- Do not identify errors by string comparison: it makes change detectors. Comparing strings is
  permissible to check properties of messages from the package under test, such as naming the
  parameter.
- Test only semantic information. If only presence matters, check `err != nil`; for identity use
  `errors.Is` or `cmpopts.EquateErrors`.
- If every `wantErr` is `nil` or `cmpopts.AnyError`, use a `wantErr bool` instead.
- If a dependency's error lacks semantics, consider filing a bug rather than parsing text.

## Subtests

Optional; use them when you need filtering, separate cleanup or parallelism. A single-input test
needs neither subtests nor a table.

- Avoid "run-on" subtests used as sequential steps. Every subtest must run alone. Unrelated ones
  become separate functions; identical logic with different inputs becomes a table; dependent
  steps go in one test body without `t.Run`. `t.Run` is fine for shared cleanup or parallelism.
- **Names** are identifiers more than prose: readable after escaping (spaces become `_`), easy to
  type, no slashes. Long descriptions go in a separate field. The name does not replace the
  inputs in the message.

## Table-driven tests

Use when many cases share one logic: output equals expected, or outputs satisfy invariants.

- Cases needing different logic go in separate functions. A simple extra case such as an error
  check may share the table if it adds no conditional flow; watch it grow.
- Keep the body unconditional where possible. Do not let row values select setup or behaviour
  (for example which codec to build); write separate test functions, sharing a helper.
- Tables may be split, one for successful output and one for errors.
- **Never identify a row by its index.** Include a description or name, and always print the
  input, even with subtests.

## Test helpers

Setup and cleanup; their failures mean the environment, not the code under test. If it takes
`*testing.T`, call `t.Helper`. Parameter order: context, then `t`, then the rest. Do not use
helpers or `t.Helper` to build assertion libraries or to obscure why a test failed. The same
applies to benchmarks and fuzz tests.

## Test package

- Same package (`package foo` in `foo_test.go`): may use unexported identifiers.
- Different package (`foo_test`): for integration tests with no obvious home, or to avoid import
  cycles.

## Framework

Only the standard `testing` package is permitted in Google's codebase: no assertion or
third-party test frameworks.

## Non-decisions

No consensus; author's choice:

- `var i int` or `i := 0`;
- `&File{}` or `new(File)`; `map[string]bool{}` or `make(map[string]bool)`;
- argument order to `cmp.Diff` (be locally consistent, label it);
- `errors.New("foo")` or `fmt.Errorf("foo")`.
