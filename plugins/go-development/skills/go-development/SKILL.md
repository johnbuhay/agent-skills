---
name: go-development
description: Standards for writing exemplary, maintainable and performant Go (Golang) products, from CLIs and HTTP/gRPC services to Kubernetes controllers and operators, built on the software-craftsmanship principles (SOLID, TDD, clean architecture). Use whenever the user asks to write, design, scaffold, refactor, review, test, profile, optimize or debug Go code; to choose a Go library or project layout; to set up golangci-lint, go modules, CI, containers or releases for a Go project; or to decide whether Go is the right tool for a job, even if they only say "write a CLI", "build a service", "add an endpoint", "make it faster" or "write a controller" in a Go repository.
metadata:
  short_description: "Design, test, review and profile Go services, CLIs and Kubernetes controllers."
  category: "Engineering"
---

# Go development

Load `software-craftsmanship:software-craftsmanship` if available for SOLID, test-driven development
and component design. Go idioms take precedence. Apply single responsibility
and interface segregation to packages, structs and small interfaces.

Follow the repository's conventions. Inspect the nearest Go module, Makefile,
lint configuration and similar code before starting. For review or diagnosis,
report evidence and suggested fixes without editing files unless asked.

## When Go is the right tool

Choose Go for: long-running services, CLIs shipped as one static binary,
Kubernetes controllers/operators and anything using client-go, concurrent
network or I/O work, and tools other teams install. Prefer something else for
a 50-line glue script (shell or Python), notebooks
and data science, or a UI. Say which and why in one line before you start.

## Non-negotiables

1. `gofmt`/`goimports` clean, `go vet` clean, `golangci-lint run` clean (config:
   `references/tooling.md`). `go test -race ./...` passes.
2. Errors are values: return them, wrap with context
   (`fmt.Errorf("load config %s: %w", path, err)`), inspect with `errors.Is` /
   `errors.As`. No `panic` for expected failures; no `log.Fatal` outside `main`.
   Handle each error once: either log it or return it.
3. `context.Context` is the first parameter of anything that does I/O or may
   block, and is honoured (timeouts, cancellation). Never store it in a struct.
4. Every goroutine has an owner, a way to stop, and an error path
   (`references/concurrency.md`). No fire-and-forget.
5. No global mutable state and no `init()` side effects. Wire dependencies in
   `main` (or `run`) and pass them down explicitly.
6. Accept interfaces, return concrete types. Define interfaces in the consuming
   package, with only the methods it calls (often one).
7. Standard library first. Add a dependency only when it removes real work;
   prefer well-maintained ones (see the stack table). Run `govulncheck ./...`.
8. Secrets never in argv, logs, errors, test fixtures or docs. Use the platform
   secret store and keep credentials out of prompts.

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
- Detail and examples: `references/design.md`.

## Implementation workflow

1. Start from a test: table-driven, `t.Run` subtests, `t.Parallel()` where
   safe. Hand-written fakes over mock frameworks. `references/testing.md`.
2. Make it pass with the simplest code. Then refactor with the tests green.
3. Before reporting done, run:
   `gofmt -l . && go vet ./... && golangci-lint run && go test -race -cover ./...`
   plus `govulncheck ./...` when dependencies changed. Report what failed or
   was not run; never claim a check you skipped.
4. Performance work starts from a benchmark or a profile, never a guess.
   `references/performance.md`.

## The popular, boring stack (defaults; deviate with a reason)

| Need | Default | Notes |
|---|---|---|
| HTTP server | `net/http` (`ServeMux` method+wildcard patterns) | add `chi` only for middleware groups or large route trees |
| RPC | `connectrpc.com/connect` or `google.golang.org/grpc` + `buf` | Connect serves gRPC, gRPC-Web and JSON on one handler |
| CLI | `spf13/cobra`; stdlib `flag` for single-command tools | avoid `viper` globals; bind config into a struct |
| Config | env + flags into a typed struct, validated at startup | `caarlos0/env` or `kelseyhightower/envconfig` |
| Logging | `log/slog` (JSON handler in prod) | pass the logger in; no global logger |
| Postgres | `jackc/pgx/v5` + `sqlc` for queries | `pressly/goose` or `golang-migrate` for migrations |
| Metrics | `prometheus/client_golang` | `/metrics` on a separate admin port |
| Tracing | OpenTelemetry (`go.opentelemetry.io/otel`) | `otelhttp`, `otelgrpc` instrumentation |
| AWS | `aws-sdk-go-v2` | one `aws.Config` loaded in `main`, clients injected |
| Kubernetes | `client-go`, `controller-runtime` (kubebuilder) | `references/kubernetes.md` |
| Testing | stdlib `testing` + `google/go-cmp` | `testcontainers-go` for real DBs; `envtest` for controllers |
| Lint | `golangci-lint` v2 | config in `references/tooling.md` |
| Release | `goreleaser`; images with `ko` or distroless multi-stage | `references/tooling.md` |

Services (HTTP, gRPC, DB, graceful shutdown, observability):
`references/services.md`.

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

## CLI and repository conventions

- CLIs: `--help` prints full usage, safety behaviour and doc locations;
  default to dry run for anything that moves or deletes (`--yes`/`--apply` to
  act); compact one-line-per-item output; documented exit codes.
- Place new tools alongside similar commands in the repository. Update their
  usage documentation and any decision records the project maintains.
- Stage or commit changes only when requested.

## Reference files

| File | Read when |
|---|---|
| `references/design.md` | structuring packages, interfaces, errors, options, generics |
| `references/testing.md` | writing tests, fakes, golden files, fuzzing, integration tests |
| `references/concurrency.md` | goroutines, channels, errgroup, worker pools, rate limits |
| `references/services.md` | HTTP/gRPC services, DB access, config, shutdown, observability |
| `references/performance.md` | benchmarks, pprof, allocations, GC and memory limits |
| `references/tooling.md` | modules, golangci-lint config, Makefile, CI, containers, releases |
| `references/kubernetes.md` | client-go, controller-runtime, operators, kube CLIs |

_Created using Anthropic Claude._
