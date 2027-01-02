# Go compatibility

Check the affected module’s `go` directive, workspace, toolchain hints and
oldest CI job. Language semantics follow the package language version.
A newer installed toolchain alone does not change that version. For several
modules, check each separately. Flag mismatches before proposing a migration.

| Feature | First Go version | Earlier-compatible approach |
|---|---|---|
| log/slog | 1.21 | Use the existing logger |
| Integer range and per-iteration loop variables | 1.22 | Count with a conventional loop and rebind captured variables |
| ServeMux methods and wildcards | 1.22 | Use the existing router or explicit method checks |
| iter.Seq and range over functions | 1.23 | Slice or callback with explicit early exit |
| go mod tidy -diff | 1.23 | Compare files in a disposable copy |
| testing.B.Loop | 1.24 | Reset the timer, iterate b.N times and retain the result |
| testing.T.Context | 1.24 | Create a cancellable context and register cleanup |
| go get -tool and tool directives | 1.24 | Follow the repository’s existing tool pinning |
| sync.WaitGroup.Go | 1.25 | Call Add before launch, defer Done in the worker and Wait in the owner |

Use the project’s minimum compiler for verification when available.
For race testing, check the target platform and C toolchain. If unsupported,
report the gap and run ordinary tests separately. Never silently upgrade Go
or edit go.mod to make an example compile.
