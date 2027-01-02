# Concurrency in Python

Pick the model by the work. Most workspace tools are I/O-bound against a few
APIs; a thread pool with a limit is usually enough.

| Work | Use |
|---|---|
| A handful of blocking HTTP or subprocess calls in parallel | `concurrent.futures.ThreadPoolExecutor(max_workers=N)` |
| Many concurrent network calls, websockets, streaming | `asyncio` with `httpx.AsyncClient` / `aiohttp` |
| CPU-bound pure Python | `ProcessPoolExecutor`; or vectorise (polars, numpy); or move the hot path to Go |
| Background job that outlives the CLI | a supervised worker with explicit shutdown |

The GIL limits CPU parallelism in threads on the default build. Free-threaded
builds exist (3.13+), but do not rely on them unless the deployment uses one.

## Bounded input

For a large iterable, submit a batch at a time. Unlike a semaphore alone,
this caps pending tasks as well as active work. Stream the results before
reading the next batch. For variable latency, use a bounded producer queue
and a fixed worker pool to keep workers busy.

```python
from itertools import islice


def batches(items, limit=32):
    iterator = iter(items)
    while batch := list(islice(iterator, limit)):
        yield batch


async def stream_pages(client, urls):
    for batch in batches(urls):
        for page in await fetch_all(client, batch):
            yield page
```

## Threads

```python
with ThreadPoolExecutor(max_workers=8) as pool:
    for batch in batches(urls):
        futures = [pool.submit(fetch, url) for url in batch]
        for future in as_completed(futures):
            try:
                consume(future.result())
            except FetchError:
                record_failure()
```

- Always bound `max_workers`. Collect errors and report them together, or
  cancel the remaining work on the first error.
- A `requests.Session` is not documented as thread-safe. Use one per
  thread, or an `httpx.Client` (thread-safe).
- Guard shared mutable state with `threading.Lock`, or better, return
  results and merge them in the main thread.

## asyncio

```python
async def fetch_all(client: httpx.AsyncClient, urls: list[str]) -> list[Page]:
    limit = asyncio.Semaphore(10)

    async def one(url: str) -> Page:
        async with limit:
            resp = await client.get(url, timeout=10)
            resp.raise_for_status()
            return Page.from_json(resp.json())

    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(one(u)) for u in urls]
    return [t.result() for t in tasks]
```

- Use `TaskGroup` (3.11+) for structured concurrency: if one task fails the
  rest are cancelled, and errors surface as an `ExceptionGroup`. Avoid a
  bare `create_task` whose result nobody awaits.
- Clean up in `finally`. If you catch `asyncio.CancelledError` to release
  resources, re-raise it so cancellation reaches the caller. Test cancellation
  after a worker signals readiness, then assert the task terminates.
- Use `asyncio.timeout()` for deadlines. Never call blocking code in a
  coroutine; use `asyncio.to_thread` for unavoidable blocking calls.
- Use `asyncio.run(main())` once at the entry point. Do not mix event
  loops.
- Don't make a CLI async just because a library offers it. Async pays off
  when there are hundreds of concurrent calls.

## Rate limits, retries, timeouts

- Every network call has a timeout. `requests` has none by default.
- Retry only idempotent requests and retryable failures (429, 5xx,
  connection errors). Use exponential backoff with jitter, honour
  `Retry-After`, and cap attempts. Use `urllib3.Retry` on the session
  adapter, `tenacity`, or an injected-sleep loop you can test. boto3 and
  the Kubernetes client already retry, so do not stack retries on top.
- Client-side rate limit with a semaphore plus a token bucket when an API
  publishes limits (Jira, Confluence, Slack tiers).

## Subprocesses

- `subprocess.run([...], check=True, capture_output=True, text=True,
  timeout=...)`. Pass a list argv. Send secrets on stdin (`input=`), never
  in argv.
- Detached background processes need `start_new_session=True`, stdout and
  stderr redirected to a log file, a pid file, and a documented way to stop
  them.

_Created using Anthropic Claude._
