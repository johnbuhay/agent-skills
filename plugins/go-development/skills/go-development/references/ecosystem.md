# Choosing Go and its libraries

## When Go is the right tool

Choose Go for: long-running services, CLIs shipped as one static binary,
Kubernetes controllers/operators and anything using client-go, concurrent
network or I/O work, and tools other teams install. Prefer something else for
a 50-line glue script (shell or Python), notebooks
and data science, or a UI. Explain the tradeoff when asked to choose a language.

## Library options

Prefer dependencies already in the module. Check toolchain support and maintenance before proposing additions.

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
| Kubernetes | `client-go`, `controller-runtime` (kubebuilder) | `kubernetes.md` |
| Testing | stdlib `testing` + `google/go-cmp` | `testcontainers-go` for real DBs; `envtest` for controllers |
| Lint | `golangci-lint` v2 | config in `tooling.md` |
| Release | `goreleaser`; images with `ko` or distroless multi-stage | `tooling.md` |

Services (HTTP, gRPC, DB, graceful shutdown, observability):
`services.md`.

## CLI and repository conventions

- CLIs: `--help` prints full usage, safety behaviour and doc locations;
  default to dry run for anything that moves or deletes (`--yes`/`--apply` to
  act); compact one-line-per-item output; documented exit codes.
- Place new tools alongside similar commands in the repository. Update their
  usage documentation and any decision records the project maintains.
- Stage or commit changes only when requested.
