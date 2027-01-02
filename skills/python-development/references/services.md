# Services, clients and integrations

## CLI entry point

```python
def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.debug else logging.WARNING,
        format="%(levelname)s %(name)s: %(message)s",
    )
    quiet_noisy_loggers()  # urllib3, requests, asyncio -> WARNING
    try:
        config = load_config(args.config)
        with make_session() as session:
            app = App(config, session=session, clock=time.time)
            return app.run(args)
    except ConfigError:
        print("Invalid configuration", file=sys.stderr)
        return 2
    except ToolError:
        print("Operation failed", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

## HTTP clients

- Use one `requests.Session` or `httpx.Client` per tool run, created in
  `main` and injected. With Requests, pass a timeout on each call,
  e.g. `session.get(url, timeout=(3, 10))` for connect and read. With HTTPX,
  configure `httpx.Client(base_url=origin, timeout=httpx.Timeout(10, connect=3))`.
  Bound total elapsed time across retries. Retry only safe operations.
- Call `raise_for_status()`, or check the status explicitly, before
  decoding. Map 401/403 to an auth error with a hint about how to log in
  again.
- Paginate with a generator that yields items, so callers stream and stop
  early.
- Never log full URLs with query strings, headers or bodies. They carry
  tokens.

## Web services (FastAPI)

- Routers stay thin: validate with pydantic models, call a service object
  provided through `Depends`, and map domain errors to `HTTPException` in
  one exception handler.
- Use sync `def` endpoints unless every dependency is async. One blocking
  call in an `async def` stalls the event loop for every request.
- Use `lifespan` for startup and shutdown (DB pool, HTTP client). Run
  `uvicorn` behind the platform's ingress. On Kubernetes, handle SIGTERM
  gracefully (uvicorn does) and keep readiness separate from liveness.
- Generate OpenAPI from code and review it as API design, checking compatibility with existing consumers.

## Data access

- SQLAlchemy 2.x with `select()` style and typed `Mapped[...]` models, or
  Core for reporting queries. Use `psycopg` 3 for Postgres. Use one engine
  per process, and keep sessions scoped to a unit of work.
- Watch for N+1 queries. Eager-load (`selectinload`) or write the join.
- Alembic migrations are reviewed like code and must work with both the
  previous and the next app version.
- Local tools use `sqlite3` or `duckdb` from the standard library or one
  dependency, with a schema version table.

## Configuration

- One typed config object, loaded and validated at startup with all errors
  reported together. One option is YAML in `config/<tool>.yaml`
  (git-ignored) with a tracked `.example.yaml`. In services:
  `pydantic-settings` from the environment.
- Config holds attributes and names of secrets, never secret values.

## Logging and observability

- `logging.getLogger(__name__)` per module. Configure handlers only in
  `main`. Use a JSON formatter in services (`python-json-logger`, or a small
  `logging.Formatter`), and add a request ID and trace ID through
  `contextvars`.
- `--debug` in CLIs logs step names and URL paths only (see
  `integration-patterns.md`).
- `prometheus_client` for metrics on a separate port. Keep label
  cardinality bounded (route templates, never user IDs).
- Use OpenTelemetry auto-instrumentation (`opentelemetry-instrument`) or
  the per-library instrumentors (FastAPI, httpx, SQLAlchemy).

## AWS (boto3)

- Create one `boto3.Session(profile_name=..., region_name=...)` in `main`,
  and pass clients down. Credentials come from the default chain (SSO
  profile locally, IRSA or Pod Identity in cluster). Never read or embed
  keys.
- Use paginators (`client.get_paginator("list_clusters")`) for lists and
  waiters for state changes. Use `botocore.config.Config(retries={"mode":
  "adaptive"})` when throttled.
- Add type stubs with `boto3-stubs[eks,ec2,...]` for editor and type
  checker support.
- Tests use `botocore.stub.Stubber` or `moto`. Never point tests at real
  accounts.

## Kubernetes (Python client)

- `config.load_kube_config(context=...)` with an explicit context for
  anything destructive. Use `load_incluster_config()` in pods.
- Prefer `kubectl` plus `jq` for one-off reads, and Go for controllers. The
  Python client fits scripted reports and audits over many clusters.
- Dry run by default (`dry_run="All"` on writes), print the context and
  namespace before acting, and bound concurrency across clusters.

_Created using Anthropic Claude._
