# Services: HTTP, gRPC, data, config, observability

## main and run

```go
func main() {
	ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer stop()
	if err := run(ctx, os.Getenv, os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}

func run(ctx context.Context, getenv func(string) string, out io.Writer) error {
	cfg, err := config.Load(getenv)
	if err != nil {
		return err
	}
	log := slog.New(slog.NewJSONHandler(out, &slog.HandlerOptions{Level: cfg.LogLevel}))
	db, err := pgxpool.New(ctx, cfg.DatabaseURL)
	if err != nil {
		return fmt.Errorf("connect db: %w", err)
	}
	defer db.Close()

	svc := orders.NewService(postgres.NewStore(db), time.Now)
	srv := &http.Server{
		Addr:              cfg.Addr,
		Handler:           httpapi.NewHandler(log, svc),
		ReadHeaderTimeout: 5 * time.Second,
		ReadTimeout:       30 * time.Second,
		WriteTimeout:      30 * time.Second,
		IdleTimeout:       120 * time.Second,
	}
	return serve(ctx, srv, cfg.ShutdownTimeout)
}
```

`run` is testable end to end: start it in a test with a fake `getenv`, hit it
with an HTTP client, cancel the context.

## Graceful shutdown

```go
func serve(ctx context.Context, srv *http.Server, grace time.Duration) error {
	errc := make(chan error, 1)
	go func() { errc <- srv.ListenAndServe() }()
	select {
	case err := <-errc:
		return err
	case <-ctx.Done():
	}
	shCtx, cancel := context.WithTimeout(context.Background(), grace)
	defer cancel()
	return srv.Shutdown(shCtx)
}
```

On Kubernetes: fail readiness first, wait for endpoints to drain (a preStop
sleep or a delay after SIGTERM), then `Shutdown`, all inside
`terminationGracePeriodSeconds`. Liveness must not depend on downstreams.

## HTTP

- Routing with the stdlib mux: `mux.HandleFunc("GET /orders/{id}", h.getOrder)`,
  `r.PathValue("id")`. Method mismatch returns 405 automatically.
- Handlers are thin: decode, validate, call the domain, encode. Map domain
  errors to status codes in one place.
- Limit bodies (`http.MaxBytesReader`), reject unknown JSON fields where
  strictness matters (`dec.DisallowUnknownFields()`).
- Middleware is `func(http.Handler) http.Handler`: request ID, recover, access
  log, otelhttp, auth, in that outer-to-inner order.
- Clients: one shared `*http.Client` with a timeout and a tuned `Transport`
  (`MaxIdleConnsPerHost`); always `defer resp.Body.Close()` and drain if you
  stop reading early; check status before decoding.
- Errors in a consistent JSON shape (RFC 9457 problem details is a good
  default). Never leak internal error text to clients; log it with the
  request ID.

## gRPC / Connect

- Protobuf schemas managed with `buf` (`buf lint`, `buf breaking` in CI,
  `buf generate`). Generated code is committed or generated in CI, decide once
  per repo.
- Connect (`connectrpc.com/connect`) gives gRPC, gRPC-Web and plain JSON from
  one handler on `net/http`; prefer it for new services unless the platform
  mandates grpc-go.
- Interceptors for auth, logging, metrics, tracing; deadlines propagate via
  context. Return status codes deliberately (`NotFound`, `InvalidArgument`,
  `Unavailable` for retryable).

## Data access

- `pgx/v5` with `pgxpool`; size the pool for the database, not the pod count
  times hope.
- `sqlc` generates type-safe Go from SQL; keep queries in `.sql` files and
  review them like code. ORMs (GORM) hide N+1 queries and locking; avoid in
  services that must perform.
- Transactions in the adapter with a helper `func (s *Store) inTx(ctx, func(pgx.Tx) error) error`;
  the domain expresses a unit of work through its interface, not through
  `pgx.Tx`.
- Migrations are versioned files (`goose`, `golang-migrate`), run as a
  separate job/step, forward-compatible with the previous app version.

## Configuration

- One typed `Config` struct, loaded from env (12-factor) plus flags for CLIs,
  validated at startup with every problem reported at once (`errors.Join`).
- Defaults in code, documented in `--help` and README. No config reads
  scattered through the code; pass the values needed.
- Secrets come from the environment or a mounted file provided by the
  platform (External Secrets, Secrets Manager); never logged, never in
  `Config.String()`.

## Observability

- Logs: `log/slog`, JSON in production, text locally. Structured attributes
  (`slog.String("order_id", id)`), request ID and trace ID on every line, no
  PII or secrets. Levels: Error is actionable, Info is rare and useful, Debug
  off by default.
- Metrics: `client_golang`; RED for request paths (rate, errors, duration
  histogram), USE for pools and queues. Label cardinality stays bounded: route
  templates, not raw paths; never user IDs.
- Tracing: OpenTelemetry SDK set up in `main`, propagated through context;
  `otelhttp.NewHandler`, `otelhttp.NewTransport`, `otelgrpc`, pgx tracer.
- Health: `/livez` (process is alive), `/readyz` (can serve: dependencies
  reachable, warm-up done). Admin endpoints (`/metrics`, `/debug/pprof`) on a
  separate port not exposed through ingress.

## Security

- Validate input at the edge; parameterised queries only (sqlc/pgx do this).
- `crypto/rand` for tokens, `crypto/subtle.ConstantTimeCompare` for secrets.
- TLS config from the platform (mesh mTLS on EKS/Istio); do not roll your own.
- `govulncheck` in CI; `gosec` through golangci-lint.

_Created using Anthropic Claude._
