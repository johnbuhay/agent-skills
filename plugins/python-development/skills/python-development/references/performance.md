# Performance

Measure, change one thing, measure again. Most slowness in workspace tools is
network round trips, not Python.

## Measure

- Wall time first: `time ./scripts/x.py ...`, plus a count of HTTP calls
  (log them at debug level, or count them in the fake transport).
- CPU profile: `python -m cProfile -o prof.out script.py ...`, then
  `uvx snakeviz prof.out`. Use `uvx pyinstrument script.py` for a readable
  call tree.
- A running process: `uvx py-spy top --pid N` or
  `py-spy record -o flame.svg --pid N`. These need no code change (on macOS
  they need sudo).
- Memory: `tracemalloc` snapshots, or `uvx memray run` with
  `memray flamegraph`.
- Micro-benchmarks: `python -m timeit`, or `pytest-benchmark` in packages.
  Compare several runs; single numbers lie.

## Common wins, in the order they usually matter

1. **Fewer round trips:** batch API calls, use bulk endpoints, cache
   unchanged results in a local state file (hash, version), and skip work
   when nothing changed.
2. **Bounded concurrency** for independent I/O (`concurrency.md`).
3. **Right data structures:** `set`/`dict` lookups over list scans,
   `collections.deque` for queues, `bisect` for sorted inserts,
   `heapq` for top-N.
4. **Streaming:** iterate files line by line, use `json` per record (JSONL),
   use generators instead of building lists, and `itertools` for chaining
   and batching (`itertools.batched`, 3.12+).
5. **Work in C:** built-ins (`sum`, `sorted`, `str.join`), `re` compiled once,
   and polars or duckdb for tabular data instead of Python loops over rows.
6. **Avoid repeated work:** hoist invariants out of loops, use
   `functools.cache` for pure functions, and compile regexes at module
   level (a constant is fine; import-time I/O is not).

## Startup time (CLIs)

- Import heavy modules (playwright, pandas, boto3) lazily inside the
  command that needs them, so `--help` and fast paths stay fast. Measure with
  `python -X importtime script.py --help 2>&1 | sort -t'|' -k2 -n | tail`.
- `uv run --script` caches the environment after the first run. The first
  run after a dependency change is slow; that is expected.

## When Python is not enough

- If the profile shows pure-Python CPU as the bottleneck after the steps
  above, move the hot path into a vectorised library, or rewrite the
  component in Go (`go-development`). Don't reach for C extensions in
  workspace tooling.

_Created using Anthropic Claude._
