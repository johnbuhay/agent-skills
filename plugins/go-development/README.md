# Go development

Use the Go skill for implementation, review, testing and profiling in Go
modules. The Go developer agent handles independent assignments.

```text
/plugin marketplace add johnbuhay/agent-skills
/plugin install go-development@johnbuhay-marketplace
```

Try `/go-development:go-development Review this Go worker pool for leaks`.
Select `go-development:go-developer` for a focused assignment such as adding
a cancellation test and fixing the failing worker.

The [skill](skills/go-development/SKILL.md) includes ten guides covering
compatibility, review, design, library selection, testing, concurrency,
services, performance, tooling and Kubernetes.
Use the project's Go toolchain for local checks. The software-craftsmanship
plugin is optional. Reviews and diagnosis leave the checkout unchanged.

## Local verification

Prefer the project’s local checks. From the module root, the fallback
`bash <plugin-root>/skills/go-development/scripts/verify-go.sh` checks
formatting without rewriting files, runs vet, then tests with the race
detector and coverage. Inspect project tests before running them.

To test the plugin itself, run `bash tests/test-examples.sh` and
`bash tests/test-verification.sh` from this directory. Use Go 1.22+ with
race support and a C compiler. The example test uses the pinned x/sync
module in tests/fixtures/go.sum. Cache it before running offline.
