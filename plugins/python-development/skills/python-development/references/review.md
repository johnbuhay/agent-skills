# Read-only Python review

Read the requested diff, surrounding contracts and existing tests. Do not
run builds, imports, tests or formatters during review. Identify what would
demonstrate the failure using a small synthetic example.

1. Check minimum Python support, inputs, output types, exit codes and how
   errors cross the CLI or service boundary.
2. Trace resource ownership, cancellation and timeout paths. A worker that
   catches CancelledError and returns normally hides cancellation from its
   caller. Recommend cleanup in finally or re-raising after cleanup.
3. Look for credentials in diagnostics, unbounded queues, global state,
   external calls in tests and changes to dependency or lockfile policy.
4. For each actionable issue give severity, path, line, concrete trigger,
   consequence and smallest fix. Separate hypotheses from reproduced issues.
   If no issue is supported, state that and name unverified behavior.
