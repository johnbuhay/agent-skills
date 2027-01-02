# Concurrency

"Don't communicate by sharing memory; share memory by communicating", but use
a mutex when it is simpler. Concurrency is a tool for throughput or latency,
not a default.

## Rules

1. The function that starts a goroutine is responsible for its end. Make
   `go` statements visible at the call site; APIs should be synchronous and
   let the caller add concurrency.
2. Every goroutine can be stopped (context or closed channel) and reports its
   error somewhere.
3. Bound concurrency. Unbounded `go` in a loop over input is a production
   incident waiting for a large input.
4. The sender closes a channel, never the receiver. Closing is a broadcast,
   not a resource release.
5. Run `-race` in tests and CI. A data race is undefined behaviour.

## errgroup: the default for "do N things, fail fast"

```go
g, ctx := errgroup.WithContext(ctx)
g.SetLimit(8) // bounded parallelism
for _, id := range ids {
	g.Go(func() error {
		return process(ctx, id) // ctx cancelled on first error
	})
}
if err := g.Wait(); err != nil {
	return fmt.Errorf("process batch: %w", err)
}
```

`golang.org/x/sync/errgroup`. Loop variables are per-iteration (Go 1.22+), so
no `id := id` copy. For no-error fan-out in Go 1.25+, `sync.WaitGroup.Go(func(){...})`.

## Collecting results

- Write into a pre-sized slice by index (no lock needed, each goroutine owns
  its slot), or send on a channel and collect in one goroutine.
- Guard shared maps with `sync.Mutex`; `sync.Map` only for append-mostly
  caches with disjoint keys.

## Pipelines and worker pools

```go
if workers <= 0 {
	return fmt.Errorf("workers must be positive, got %d", workers)
}
if err := ctx.Err(); err != nil {
	return err
}
parent := ctx
jobs := make(chan Job)
g, ctx := errgroup.WithContext(ctx)
g.Go(func() error { // producer
	defer close(jobs)
	for _, j := range input {
		select {
		case jobs <- j:
		case <-ctx.Done():
			return ctx.Err()
		}
	}
	return nil
})
for range workers { // Go 1.22+
	g.Go(func() error {
		for {
			select {
			case <-ctx.Done():
				return ctx.Err()
			case j, ok := <-jobs:
				if !ok {
					return nil
				}
				if err := ctx.Err(); err != nil {
					return err
				}
				if err := handle(ctx, j); err != nil {
					return err
				}
			}
		}
	})
}
if err := g.Wait(); err != nil {
	return err
}
return parent.Err() // Wait cancels the derived context even on success.
```

- Every blocking send/receive sits in a `select` with `ctx.Done()`.
- Unbuffered channels by default; a buffer is a performance decision with a
  stated size reason.

## Timeouts, rate limits, retries

- `context.WithTimeout` per outbound call; set `http.Client.Timeout` or
  per-request contexts. The zero `http.Client` has no timeout.
- `golang.org/x/time/rate` for client-side rate limiting.
- Retries: exponential backoff with jitter, cap attempts, retry only
  idempotent operations and retryable errors (5xx, throttling, timeouts),
  honour `ctx`. The AWS SDK and client-go already retry; do not stack retries.
- `singleflight` to collapse duplicate concurrent fetches of the same key.

## Synchronisation primitives

- `sync.Mutex` / `RWMutex` (RW only when reads dominate and are long),
  `sync.Once` / `sync.OnceValue` for lazy init, `atomic.Int64` etc. for
  counters.
- Keep the critical section small; never hold a lock while doing I/O or
  calling unknown code.
- Document which fields a mutex guards by placing them right below it.

## Leaks and debugging

- Test for leaks with `go.uber.org/goleak` (`goleak.VerifyTestMain(m)`).
- `GOTRACEBACK=all`, `/debug/pprof/goroutine?debug=2` show stuck goroutines.
- Deadlock symptoms: all goroutines asleep (runtime panic) or a growing
  goroutine count in metrics (`go_goroutines`).

_Created using Anthropic Claude._
