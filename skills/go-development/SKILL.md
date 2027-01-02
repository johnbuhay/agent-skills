---
name: go-development
description: Design, implement, review, test, debug and profile Go code in modules, libraries, CLIs, HTTP and gRPC services and Kubernetes controllers. Use for Go toolchain and dependency questions. Leave Helm templates, Argo operations, production incidents and unrelated YAML to their specialists.
metadata:
  short_description: "Design, test, review and profile Go services, CLIs and Kubernetes controllers."
  category: "Engineering"
---

Resolve `${CLAUDE_SKILL_DIR}` to the directory containing this SKILL.md if the client does not expand it.

# Go development

## Establish scope

Inspect the nearest go.mod, any active go.work, toolchain directives, CI
matrix, contribution guide and relevant build targets. Follow local conventions.
Check `references/compatibility.md` before adopting a newer API or syntax.
Ask before raising the Go minimum, changing toolchains, adding dependencies,
upgrading libraries or rewriting module files. A local compiler may be newer
than the versions supported by the project.

Use this skill for Go code. For upstream Argo changes, let the Argo developer
own the patch and provide Go guidance. Leave chart authoring to the Helm
specialist and live incidents to the operator or SRE. Consult
`google-go-style`<!-- optional-skill --> for Google style requests or
`software-craftsmanship`<!-- optional-skill --> for cross-language design
questions when available. Neither is required.

## Choose a mode

- **Review** the diff using `references/review.md`. Report findings by impact.
- **Diagnose** with a minimal reproducer. Separate observations from hypotheses.
  Measure the baseline before suggesting performance changes.
- **Design** around the caller’s constraints. Explain tradeoffs and stop at
  a proposal unless implementation was requested.
- **Implement** only requested changes. Start with a focused failing test,
  make it pass, refactor and rerun it. Compare benchmarks on identical inputs.

Keep reviews, diagnosis and design read-only. Use a disposable copy for
commands that may write files. Keep checks local. Ask before accessing live
systems, deleting resources, publishing, staging, committing or pushing.

## Engineering checks

Prefer the standard library and small consumer-owned interfaces. Pass context
through blocking operations. Bound concurrency and define who cancels and
joins each goroutine. Wrap errors with context and handle each once. Keep
secrets out of arguments, logs, prompts and fixtures.

Inspect and prefer the repository’s local verification targets. Otherwise run
`bash "${CLAUDE_SKILL_DIR}/scripts/verify-go.sh"` from
each affected module root. It checks formatting, vet and race-enabled tests.
Run project lint and vulnerability checks when applicable. Report unavailable
tools or unsupported race builds. Never treat a skipped check as passing.

Return findings or changes, supporting evidence, checks and remaining risks.

## References

Read only the guides needed for the assignment.

| Guide | Use for |
|---|---|
| `references/compatibility.md` | Language, standard library and toolchain gates |
| `references/review.md` | Review checklist and severity |
| `references/design.md` | Layout, idioms, interfaces, errors and generics |
| `references/ecosystem.md` | Language choice, library options and CLI conventions |
| `references/testing.md` | Fakes, fuzzing, integration and table tests |
| `references/concurrency.md` | Workers, cancellation, retries and limits |
| `references/services.md` | HTTP, gRPC, storage and shutdown |
| `references/performance.md` | Benchmarks, profiles and memory |
| `references/tooling.md` | Modules, lint, builds, CI and releases |
| `references/kubernetes.md` | Controllers, operators and cluster clients |

_Created using Anthropic Claude._
