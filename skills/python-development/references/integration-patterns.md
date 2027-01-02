# Integration lessons for Python tools

## Thin CLI, shared package

Keep argument parsing, wiring and exit codes in the executable. Put shared
policy and adapters in an importable package. Test the entry point with an
injected runner, a temporary home and fake services. Keep stdout machine
readable and send diagnostics to stderr.

## Credentials and sessions

Use the platform's supported identity SDK or secret store. Keep identifiers
in config. Treat cookies, redirects, headers, query strings and response
bodies as sensitive. Log an operation name, status and correlation ID.
Review exception paths too. Never ask for a real login or dump a keychain.
On macOS, isolate keychain integration tests in a disposable store. Prefer
a fake adapter in routine tests. Distinguish missing entries from denied
access and a locked store.

Use a scoped client per origin and an explicit timeout. Respect expiry,
rotation and logout. Serialize refreshes to prevent duplicate work and
stop on revoked authorization. Keep interactive authentication with the
user through the provider's supported flow.

## Safe sync

Compare stable content hashes with the last successful checkpoint. Show a
dry-run diff and avoid remote writes for unchanged items. Use conditional
updates to detect concurrent edits. Persist the new checkpoint atomically
only after success. Bound retries for transient failures and honor Retry-After.
Test an interrupted batch followed by a rerun.

## Tests and portability

Use a loopback HTTP server bound to an ephemeral port or an injected fake
transport. Exercise redirect boundaries, expired sessions, timeouts, malformed
responses and redaction with synthetic sentinels. Shut down the server and
join threads in cleanup. Verify that diagnostics never contain the sentinel.

Use pathlib and subprocess timeouts for portability across macOS and Linux.
Run the smallest failing case with sanitized inputs before considering any
authorized live investigation. Record which external behavior remains untested.

_Adapted from material created using Anthropic Claude._
