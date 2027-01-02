# Performance

Measure, change one thing, measure again. Clear code first; optimise the hot
path a profile points at, and keep the benchmark that proved it.

## Benchmarks

This example uses Go 1.24+. See `compatibility.md` for older modules.

```go
func BenchmarkEncode(b *testing.B) {
	in := sampleOrders(1000)
	b.ReportAllocs()
	for b.Loop() {
		_ = Encode(in)
	}
}
```

- `b.Loop()` keeps setup out of the timing and stops the compiler eliding the
  work. Sub-benchmarks with `b.Run` for input sizes.
- Compare with statistics, not eyeballing:
  `go test -run=^$ -bench=Encode -count=10 > old.txt`, change,
  same into `new.txt`, then `go tool benchstat old.txt new.txt`
  (use an existing benchstat binary or request approval to add the tool).
- Run on a quiet machine; laptops throttle. Treat < 5% as noise unless
  benchstat says otherwise.

## Profiling

- Benchmarks: `-cpuprofile cpu.out -memprofile mem.out`, then
  `go tool pprof -http=: cpu.out`.
- Services (only with approval for a live target): `net/http/pprof` on the admin port;
  `go tool pprof -http=: http://host:6060/debug/pprof/profile?seconds=30`,
  `/heap`, `/goroutine`, `/mutex`, `/block` (enable the rate first).
- `go tool trace` for latency, scheduling and GC pauses.
- Continuous profiling (Pyroscope, Grafana Profiles) in production finds what
  benchmarks miss.
- Profile-guided optimisation: drop a representative CPU profile at
  `default.pgo` in the main package; `go build` uses it (typically a few
  percent). Refresh it as the code changes.

## Allocation and memory

- Check escape analysis: `go build -gcflags=-m ./pkg 2>&1 | grep escapes`.
- Pre-size: `make([]T, 0, n)`, `make(map[K]V, n)`, `strings.Builder.Grow`.
- Avoid `[]byte`/`string` conversions in loops; use `bytes`/`strings`
  functions directly, `strconv.Append*` into a reusable buffer.
- `sync.Pool` for short-lived, frequently allocated buffers on proven hot
  paths; reset before `Put`.
- Stream instead of loading: `json.NewDecoder(r)`, `bufio.Scanner` (raise the
  buffer for long lines), `io.Copy`.
- Pointers in big slices cost GC scan time; slices of values are often faster.
- Interface method calls and `reflect` (including `encoding/json`) cost; for
  JSON-heavy hot paths measure alternatives, but default to the stdlib.

## Runtime settings in containers

- `GOMAXPROCS` follows the container CPU limit in current Go releases
  (cgroup-aware). On older toolchains use `go.uber.org/automaxprocs`.
- Set `GOMEMLIMIT` to roughly 80-90% of the memory limit so the GC works harder
  before an OOM kill, e.g. from the Downward API (`resourceFieldRef:
  limits.memory`) or a fixed value. Leave `GOGC` at default unless a profile
  says otherwise.
- Watch `go_memstats_*`, `go_gc_duration_seconds`, `go_goroutines` and the
  `/runtime/metrics` set exposed by client_golang.

## Common wins, in the order they usually matter

1. Fewer round trips: batch DB queries, avoid N+1, reuse HTTP connections.
2. Right concurrency: bounded parallel I/O (`concurrency.md`).
3. Fewer allocations in the hot loop.
4. Better algorithms and data structures (map lookup vs slice scan).
5. Micro-optimisations last, each with a benchmark.

_Created using Anthropic Claude._
