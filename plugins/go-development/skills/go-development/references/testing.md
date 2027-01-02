# Testing Go

TDD with the standard `testing` package. Tests are documentation; make them
read that way.

## Table-driven tests

This example uses Go 1.22 loop semantics. For older modules, rebind
`tt := tt` inside the loop before starting parallel subtests. Keep tests
using `t.Setenv` serial, including their ancestors.

```go
func TestParseDuration(t *testing.T) {
	t.Parallel()
	tests := []struct {
		name    string
		in      string
		want    time.Duration
		wantErr error
	}{
		{name: "minutes", in: "5m", want: 5 * time.Minute},
		{name: "empty", in: "", wantErr: ErrEmpty},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			t.Parallel()
			got, err := ParseDuration(tt.in)
			if !errors.Is(err, tt.wantErr) {
				t.Fatalf("ParseDuration(%q) error = %v, want %v", tt.in, err, tt.wantErr)
			}
			if got != tt.want {
				t.Errorf("ParseDuration(%q) = %v, want %v", tt.in, got, tt.want)
			}
		})
	}
}
```

- Failure messages say `Func(input) = got, want want`. Use `t.Fatalf` only when
  continuing is pointless.
- Compare structs with `cmp.Diff(want, got)` from `github.com/google/go-cmp`
  (`-want +got` in the message); `cmpopts.IgnoreFields`, `EquateApproxTime`.
- Helpers call `t.Helper()`; cleanup with `t.Cleanup`; temp files with
  `t.TempDir()`; env with `t.Setenv`; contexts with `t.Context()` (Go 1.24+).
- Test the exported behaviour from `package foo_test` by default; internal
  tests (`package foo`) only for tricky unexported logic.

## Fakes, not mocks

- The consumer-owned small interface makes a hand-written fake a few lines:

```go
type fakeStore struct {
	mu     sync.Mutex
	orders map[string]Order
	err    error
}

func (f *fakeStore) SaveOrder(_ context.Context, o Order) error {
	f.mu.Lock()
	defer f.mu.Unlock()
	if f.err != nil {
		return f.err
	}
	if f.orders == nil {
		f.orders = make(map[string]Order)
	}
	f.orders[o.ID] = o
	return nil
}
```

- Assert on state and outputs, not on call sequences. Generated mocks
  (`mockgen`, `mockery`) couple tests to implementation; use them only for
  wide third-party interfaces you cannot narrow.
- HTTP: `httptest.NewServer` for a fake upstream, `httptest.NewRecorder` to
  test handlers directly. Inject `*http.Client` / base URL.
- Time: inject `func() time.Time`; for code with timers and goroutines use
  `testing/synctest` (`synctest.Test(t, func(t *testing.T) {...})`) so sleeps
  run on a fake clock instantly. No real `time.Sleep` in tests.

## Golden files

- For large outputs (rendered templates, CLI output, generated code): compare
  against `testdata/<name>.golden`, regenerate with a `-update` flag:
  `var update = flag.Bool("update", false, "update golden files")`.
- `testdata/` is ignored by the go tool; put fixtures there.

## Integration tests

- Real dependencies via `testcontainers-go` (Postgres, Redis, LocalStack), or
  a `//go:build integration` tag, or `if testing.Short() { t.Skip(...) }`.
  CI runs both: `go test ./...` and `go test -tags integration ./...`.
- Each test owns its data (unique schema or IDs); never depend on order.
- Never point tests at shared or production accounts, clusters or keychains.

## Fuzzing, examples, benchmarks

- `func FuzzParse(f *testing.F)` for parsers and decoders; seed with
  `f.Add(...)`; crashers land in `testdata/fuzz/` and become regression tests.
- `func ExampleClient_Get()` with `// Output:` doubles as docs and a test.
- Benchmarks (Go 1.24+): `func BenchmarkX(b *testing.B) { for b.Loop() { ... } }`;
  see `performance.md`.

## Discipline

- Regression test first for every bug, then the fix.
- `go test -race -shuffle=on ./...` in CI; flaky tests are bugs, fix or delete.
- Coverage is a flashlight, not a target: `go test -coverprofile=c.out` then
  `go tool cover -html=c.out` to find untested branches that matter.
- Keep unit tests fast (whole package well under a second) so they run on
  every save.

_Created using Anthropic Claude._
