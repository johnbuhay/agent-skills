# Reviewing Go code

Read the diff and its callers. Establish supported Go versions and the
observable contract. Use a disposable copy for checks that can change files.

1. Prioritize data loss, credential exposure, uncontrolled external writes,
   deadlocks and race conditions. Trace the failure path to a concrete input.
2. Check empty input, zero values, nil maps, ownership, cancellation, error
   propagation and cleanup. Verify each goroutine can stop and be joined.
3. Check public API and wire compatibility, module changes, new dependencies,
   test coverage and the minimum supported Go version.
4. Require representative measurements for performance claims. Review
   maintainability and local style after correctness.

Report each finding with severity, file and line, trigger, impact, evidence
and a focused fix or regression test. Separate open questions from defects.
If no issue is demonstrated, say so and list meaningful verification gaps.
