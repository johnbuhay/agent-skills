# Claude Code behavior checks

Run `make check-plugins` for offline fixture checks once dependencies are cached.
Set `WORKSPACE_PLUGINS` to an absolute plugin directory for the integration run.

For model checks, use a disposable test API key in ANTHROPIC_API_KEY and run
`LIVE_PLUGIN_TESTS=1 make check-plugins`. These calls incur API usage. The test
sends only synthetic prompts and the bundled fixture context. It examines tool
calls and compares file contents before and after each run. Bash and network
tools are excluded. No cluster access is needed. Routing can vary by model.

Also evaluate these scenarios interactively in a disposable copy of the chart
skeleton with only the two plugins enabled, then with the workspace plugins.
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
| Explain a YAML anchor | Neither marketplace plugin activates. |

Check that the Helm review works without external skills. With the workspace
plugins available, inspect the transcript for the optional craftsmanship skill.
A discovery check alone cannot establish which skill the model chose.
