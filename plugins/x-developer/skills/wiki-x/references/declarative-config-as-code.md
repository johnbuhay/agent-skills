# Declarative config as code

Makefiles, Terragrunt and YAML are three different surfaces for the same underlying discipline: describing a desired state or a set of tasks declaratively, then letting a tool decide how to get there — and all three inherit the same duplication, parameterization and drift risks that code does.

## Key ideas

- Each format has a different "declarative core" at a different level: Make declares a dependency graph between files, Terragrunt declares a hierarchy of Terraform configuration with explicit cross-unit dependencies, and YAML itself declares nothing — it's a data format that whatever reads it (Kubernetes, GitHub Actions, Ansible, a CI pipeline) interprets declaratively.
- All three face the same core tension as code: reuse via one shared definition (a Make variable, a `generate` block, a YAML anchor) makes maintenance easier but makes "where did this value actually come from" harder to answer by just reading the one file in front of you.
- Unlike application code, a config-as-code file's "test suite" is often just a dry-run or plan step (`make -n`, `terragrunt plan`, `kubectl diff`, `--dry-run`) rather than a true automated test — so the same discipline that makes TDD valuable in code (fast, cheap, repeatable feedback before a real change happens) has to be deliberately built into config workflows, since it isn't free the way a unit test framework is.
- Config drift — the live system no longer matching what the declarative file says — is the config-as-code equivalent of a stale cache or an out-of-date comment: the file keeps asserting something that stopped being true, and nothing forces it back into agreement unless something re-applies or re-validates it.
- Templating (Jinja, Helm's Go templates, Terragrunt's own HCL functions) is often reached for to solve duplication in these formats, but it reintroduces the same readability cost code templating has: a reader now has to mentally execute the template to know what the file will actually produce, which is a real cost even when the DRY win is real.

## How to apply

1. Before adding a reuse mechanism (a YAML anchor, a Terragrunt `generate` block, a Make variable), check whether the duplication it removes is true duplication of one fact that must change together, or coincidental similarity that happens to look the same today — the same DRY-versus-duplication distinction that applies to code.
2. Treat a dry-run/plan step as the equivalent of running the test suite before merging: never apply or merge a declarative change you haven't seen the diff/plan for.
3. When a config file needs templating to stay readable, ask whether the templating variable set itself has grown large enough that it deserves its own documented schema, the same way a complex function's parameters eventually deserve a parameter object.
4. Keep the "declarative core" of each format separated from imperative escape hatches (shell in a Make recipe, `local-exec` in Terraform, a script step in CI YAML) — escape hatches are sometimes necessary, but every one of them is a place the tool's own guarantees (staleness checking, plan-before-apply, schema validation) stop applying.

## Watch out for

- Config-as-code without a review process for config changes, on the theory that "it's just config, not real code" — a Makefile, a Terragrunt unit or a Kubernetes manifest is exactly as capable of causing an incident as application code is, often with less of a safety net (no compiler, often no tests) around it.
- Reaching for templating to fix a DRY problem before checking whether the target tool (Terragrunt's `include`/`generate`, Kustomize, Helm) already has a native, schema-aware mechanism for the same job.
- Assuming a dry-run/plan step is equivalent to a test. It tells you what the tool intends to do, not whether that outcome is actually correct for your system — reading the plan carefully is still a human judgment call, not an automated pass/fail.

## Related

- [make-vs-alternatives](make-vs-alternatives.md)
- [terragrunt-dry-and-live-repo-pattern](terragrunt-dry-and-live-repo-pattern.md)
- [yaml-anchors-aliases-and-merge-keys](yaml-anchors-aliases-and-merge-keys.md)
- `simple-design` page in the `wiki-craft` skill (if installed)
- `dry-yagni-and-composition` page in the `wiki-craft` skill (if installed)

## Sources

- Original synthesis for this wiki, connecting the three format-specific pages above to the simple-design/DRY ideas already cited in `wiki-craft` (Kent Beck's *Test-Driven Development: By Example*, 2002; the DRY principle as popularized in *The Pragmatic Programmer*, Andrew Hunt and David Thomas, 1999) — no single external source treats these three formats together.

_Created using Anthropic Claude._
