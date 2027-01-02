# Design in Go

How the software-craftsmanship principles map onto Go, with the idioms that
make code easy to change.

## SOLID, the Go way

| Principle | In Go |
|---|---|
| SRP | One package, one purpose. A struct owns one concern; split when a file needs two unrelated sets of imports. |
| OCP | Extend with a new type that satisfies an existing interface, or a new function value; do not add `switch kind` branches across the codebase. |
| LSP | Every implementation honours the documented contract: same error semantics (`ErrNotFound` vs nil result), context cancellation, concurrency safety. |
| ISP | Interfaces of 1-3 methods, declared by the consumer. `io.Reader` is the model. |
| DIP | Domain packages declare what they need (`type OrderStore interface{...}`); adapters (`postgres`) implement it; `main` wires them. |

## Interfaces

```go
// In package checkout (the consumer), not in package postgres.
type orderSaver interface {
	SaveOrder(ctx context.Context, o Order) error
}

type Service struct {
	orders orderSaver
	clock  func() time.Time
}

func NewService(orders orderSaver, clock func() time.Time) *Service {
	return &Service{orders: orders, clock: clock}
}
```

- Do not create an interface until there are two implementations or a test
  needs a seam. A single concrete type is fine.
- Return concrete types (`*Service`) so callers get the full API and you can
  add methods without breaking anyone.
- A compile-time check is cheap: `var _ checkout.OrderSaver = (*Store)(nil)`
  (only when the interface is exported).
- Function types are often better than one-method interfaces for injection
  (`clock func() time.Time`, `type HandlerFunc`).

## Errors

```go
var ErrNotFound = errors.New("not found")          // sentinel: compare with errors.Is

type ValidationError struct{ Field, Reason string } // type: inspect with errors.As
func (e *ValidationError) Error() string { return e.Field + ": " + e.Reason }

if err != nil {
	return fmt.Errorf("get order %s: %w", id, err) // add context, keep the chain
}
```

- Wrap with `%w` when callers may need the cause; use `%v` to hide an
  implementation detail at a package boundary.
- Translate errors at boundaries: the DB adapter maps `pgx.ErrNoRows` to the
  domain's `ErrNotFound`; the HTTP layer maps `ErrNotFound` to 404. The domain
  never imports `net/http` or `pgx`.
- `errors.Join` to return several errors (validation, cleanup).
- Context prefixes read as a path: `load config: parse yaml: line 3: ...`. No
  "failed to", no capitals, no trailing punctuation.

## Constructors and options

- Prefer a useful zero value (`var mu sync.Mutex`, `bytes.Buffer`).
- Required dependencies are constructor parameters. Optional ones:
  a config struct with documented defaults, or functional options when the
  list is long and public:

```go
type Option func(*Client)

func WithTimeout(d time.Duration) Option { return func(c *Client) { c.timeout = d } }

func New(baseURL string, opts ...Option) *Client {
	c := &Client{baseURL: baseURL, timeout: 10 * time.Second, http: http.DefaultClient}
	for _, o := range opts {
		o(c)
	}
	return c
}
```

## Composition over inheritance

- Embed for delegation, not for "is-a". Embedding exports the embedded type's
  methods, which becomes API; embed unexported fields or name them.
- Decorators wrap an interface (`type loggingStore struct{ next Store; log *slog.Logger }`),
  the Go form of middleware.

## Generics

- Use for containers, algorithms over ordered/comparable types, and typed
  helpers (`func Map[T, U any](s []T, f func(T) U) []U`). Check `slices`,
  `maps`, `cmp` first; most helpers already exist.
- Do not use generics to abstract over behaviour; that is what interfaces do.
- Constraints: `comparable`, `cmp.Ordered`, or a small interface constraint.

## Iterators

- `iter.Seq[T]` / `iter.Seq2[K, V]` for streaming results (pages from an API,
  rows from a file) without building a slice. Callers use `for v := range seq`.
- Stop work when `yield` returns false; release resources with `defer` inside
  the iterator.

## Data and APIs

- Structs passed by value when small and immutable; pointers when large,
  mutated, or holding a mutex (never copy a `sync.Mutex`; `go vet` catches it).
- Slices and maps returned from a type are shared; copy (`slices.Clone`) if the
  caller must not mutate internal state.
- JSON tags on transport types only; keep domain types free of encoding tags
  when the shapes differ. `omitzero` for zero-value structs like `time.Time`.
- Enums: typed constants with `iota` and a `String()` (`go tool stringer`), and
  validate at the boundary.
- Time: inject a clock; store and compare in UTC; use `time.Duration` in APIs,
  never bare ints of seconds.

## Package API hygiene

- Keep exports minimal; `internal/` prevents accidental public API.
- Doc comment on every package (`// Package checkout ...`) and exported name.
- Breaking a public module API means a new major version path (`/v2`).

## Layout

```
cmd/<app>/main.go        # parse flags/env, wire, call run(); nothing else
internal/<domain>/       # business logic, no framework or transport imports
internal/<adapter>/      # postgres, httpapi, awsclient: implement domain needs
pkg/                     # only for code you genuinely intend others to import
```

- Package by responsibility (`billing`, `inventory`), never by kind
  (`models`, `utils`, `helpers`, `common`). Package names are short, lower
  case, singular, and do not stutter (`user.Service`, not `user.UserService`).
- Dependencies point inward: adapters import domain, domain imports nothing of
  theirs. The compiler enforces acyclic packages; keep the graph shallow.
- `main` is `func main() { if err := run(ctx, os.Args, os.Getenv, os.Stdout); err != nil { ... os.Exit(1) } }`
  so the whole program is testable.

## Style that reviewers will check

- Names: short in small scopes (`i`, `r`, `ctx`), descriptive at package
  level. Exported identifiers have doc comments that start with the name.
  Initialisms keep case (`ID`, `URL`, `HTTPClient`). Errors: `ErrNotFound`
  sentinels, `*NotFoundError` types, messages lower case without punctuation.
- Make the zero value useful; use constructors (`NewX`) only when invariants
  need them. Functional options only when there are many optional settings.
- Return early; keep the happy path at the left margin. No `else` after
  `return`.
- Generics for type-safe containers and algorithms over many types, not to
  avoid writing two small functions. Iterators (`iter.Seq`) for streaming
  collections.
- `defer` for cleanup right after acquiring; check the error of `Close` on
  writers.
- Comments explain why. Delete dead code; git remembers.

_Created using Anthropic Claude._
