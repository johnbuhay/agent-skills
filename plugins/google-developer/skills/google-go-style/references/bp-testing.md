# Best practices: tests (auxiliary)

From [Go Style Best Practices](https://google.github.io/styleguide/go/best-practices): neither
canonical nor normative. The normative testing rules are in
[testing-decisions.md](testing-decisions.md).

## Contents

Test function owns failure · Validation APIs · Real transports · Error versus Fatal · Helper
errors · Goroutines · Field names · Setup scope · TestMain and sync.Once

## Leave failing to the Test function

Helpers that set up or clean up are idiomatic; assertion helpers that check the code are not.
When many cases share validation, in order of fit: inline it; use a table with inline checks; or
write a validator that returns an error (or a `cmp.Option` such as a transformer) and let the
test decide and report.

## Extensible validation (acceptance tests)

To let others check their implementation of your interface, as `fstest.TestFS` does:

- put it in a `<pkg>test` package;
- accept the implementation, exercise it and return an error saying which invariant broke and
  how (`ExercisePlayer(b, p) error`);
- either fail fast (simple, for quick tests) or aggregate all failures (for slow ones), with a
  structured type if they must be inspected;
- if the checker takes `*testing.T` for setup, keep going: call `t.Fatal` only for setup
  failures or a broken invariant in the system being exercised;
- do not use this to get around the assertion rule.

## Use real transports

For HTTP or RPC integrations, connect the real client to a test server (stub or fake) rather
than hand-writing a client. Use the service authors' testing library where one exists.

## t.Error or t.Fatal

Do not stop at the first problem. `t.Fatal` suits setup failures, especially in helpers, and
failures before a table loop. For one table entry: without subtests, `t.Error` then `continue`;
inside `t.Run`, `t.Fatal`.

## Errors in helpers

A failed setup usually means the test cannot continue: call `t.Fatal` in the helper rather than
return an error. Say what failed. Use `t.Cleanup` for teardown. `t.Helper` makes the failure
point at the caller's line. A helper that cannot fail the test needs no `t` at all.

## Goroutines

Never call `t.Fatal`, `t.FailNow` and friends from a goroutine other than the test's: use
`t.Error` and return. `t.Parallel` does not change this. Passing `t` around makes mistakes
harder to see.

## Field names in table entries

Prefer naming fields, especially when cases span many lines (more than 20-30), adjacent fields
share a type, or you want to omit zero values.

## Scope setup to the tests that need it

Call setup (`data := mustLoadDataset(t)`) in each test that needs it. Loading in `init` or a
package variable makes `go test -run OneTest` pay for, and fail on, setup it does not use.

## TestMain and shared setup

- Use a custom `TestMain` only when **all** tests need expensive setup **with teardown**,
  typically functional tests, and after trying simpler options. Do the work in `run(ctx, m)
  (code int, err error)` so defers run before `os.Exit`.
- Keep cases hermetic, or at least reset any global state they changed.
- `sync.Once` suits setup that is expensive, needed by only some tests and needs no teardown;
  keep the error and `t.Fatal` on it in each caller. It waits badly with contexts: a second
  caller cannot easily honour cancellation.
