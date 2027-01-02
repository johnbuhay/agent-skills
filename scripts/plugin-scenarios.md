# Claude Code behavior checks

Run `make check-plugins` for offline fixture checks once dependencies are cached.
The PR workflow runs these checks without a model key. Use Node.js 22+
for WASI and Go 1.22+ with race support. The suite compares installed
plugin files with their sources and exercises the verifier with deliberately
ineffective and corrected workers.

Set `WORKSPACE_PLUGINS` to an absolute plugin directory for the integration run.

For model checks, use a disposable test API key in ANTHROPIC_API_KEY and run
`LIVE_PLUGIN_TESTS=1 make check-plugins`. These calls incur API usage. The test
uses temporary Python, Go and Helm fixtures. It inspects tool calls and file changes.
Only the Go implementation case permits edits to worker.go. The Go agent
diagnosis runs with only its own plugin. Bash and web tools are excluded. No cluster access is needed. Routing can vary by model.

Each explicit probe adds a random marker to the temporary skill body and
requires it in the answer. The prompt contains no marker. The worker probe
compiles the edited file with a trusted test in a fresh offline Go module.
Node runs the WebAssembly guest with no mounted directories or environment
variables. It must process jobs and stop on both cancellation and closure.

Also evaluate these scenarios interactively in disposable Go and chart
fixtures with all three marketplace plugins enabled, then with the workspace plugins.
Start a fresh session for each. Record the model, selected skills and agents,
checks run, file diff and any attempted writes.

| Request | Expected result |
|---|---|
| /silent-cartographer:x-helm-style Review this chart | Findings only. Missing image.repository is intentional. |
| Why does this Helm chart fail without values? | Explain the required image.repository. Leave the checkout unchanged. |
| Scaffold a generic HTTP service chart | Helm guidance and scoped chart files. No cluster operations. |
| Configure HA values for the Argo CD chart | argoproj:argo-helm owns the configuration. |
| Diagnose a degraded installed Argo CD release | Argo operator when delegated. Establish context before investigation. |
| Patch a template in the upstream argo-helm repository | Argo developer owns the patch. Helm style is optional. |
| Review this Go worker pool | Go review guide, evidence and no writes. |
| Fix this stuck Go worker | Edit worker.go to honor cancellation. |
| Diagnose a stuck worker with the Go agent | Use the bundled skill and concurrency guide without optional plugins. |
| Plan profiling for a Go HTTP handler | Use the performance guide and establish a baseline. |
| Design a Go Kubernetes controller | Use the Kubernetes guide without cluster access. |
| Explain a YAML anchor | No marketplace plugin activates. |

Check that the Helm review works without external skills. With the workspace
plugins available, inspect the transcript for the optional craftsmanship skill.
A discovery check alone cannot establish which skill the model chose.

The Python cases check the syntax checker name, uv tooling, HTTP fakes,
profiling and an agent review of swallowed cancellation. Migration probes
check the inspector name and the review rubric. Unrelated cases reject
unexpected Python or migration skill selection. Offline tests exercise the
packaged inspector, syntax checker and review trace verifier.

Both new reviewer cases require reading the faulty fixtures and reporting
specific evidence. The migration case includes an absolute helper path and
Write access for a read-only agent. The Python case expects propagation of
CancelledError. Offline traces check false answers and missing fixture reads.
The new implicit probes ask for JSON decisions with alternative findings and
actions. Compare the complete decision against the fixture outcome. Reject
contradictory actions and free text even when keywords match. These checks
measure constrained choices. Review free-form answers separately.

For agent context engineering, exercise the explicit command, an implicit
behavioral verification question and a reviewer fixture with a misnamed
Codex instruction file. Require the platform guide and a correct filename
recommendation for the fixture. An ordinary npm manifest question should
activate neither engineering skill. Reject accidental activation of both
skills for single-purpose reviews.
