# Configuration
Configuration is the human interface for changing system behaviour without a rebuild; treat it as user-facing design and as production change.

## Key ideas
**Philosophy (what you ask the user)**
- The best configuration is none: infer from deployment, workload or existing settings where possible.
- Every setting is a question put to an operator, often during an incident. Prefer few questions, phrased as user goals rather than implementation steps.
- Keep mandatory questions minimal; turn them into optional ones with safe defaults (dry run on by default, for example). Dynamic defaults can derive values from the environment (threads from cores, heap from container memory) and stay overridable.
- Most users keep the default, so choosing it is a design decision with fleet-wide effect.
- Power users get overrides layered on high-level defaults. If many users need them, the common case was identified wrongly.

**Mechanics (how answers become behaviour)**
- Separate the authoring interface from the plain static data the system consumes (JSON, YAML, protobuf). The data can then be queried and audited.
- Generation must be hermetic: same inputs give same output, with no lookups of DNS, resource IDs or "latest" versions during evaluation. Without this, rollback and replay are unreliable.
- Evaluate first, then allow side effects.

## Safe application
A change is safe when it can be rolled out gradually, rolled back, and automatically rolled back or at least halted if operators lose control (the self-firewalling case).

## How to apply
- Keep all configuration in version control with review; give each file or directory one owner; record both the commit and when it was actually applied (they can differ).
- Validate syntax, then schema, then meaning (referenced files exist, values in range, units sane). Reject unknown field names, which are usually typos. Run the same checks pre-commit.
- Format and lint automatically.
- Once duplication becomes toil, use an existing configuration language (Jsonnet, Dhall and similar) rather than growing a data format into an accidental programming language through templating and interpolation. Unit test shared template libraries and version them so consumers migrate independently.
- Name collection entries by key rather than array position, and group related settings together.
- Choose when to generate:

| When | Gains | Costs |
|---|---|---|
| Commit the generated output | reviewers see the concrete diff; no generator at runtime | merge conflicts; unsuitable for large or secret data |
| At build time | source and output cannot drift | diff harder to review |
| At runtime | flexible | errors surface late; untrusted input needs resource limits |

- Distribution choices from the book: from mainline (simple, but running state can drift), bundled with the binary, as a separately versioned config package (hermetic and independently releasable), or read from an external store for fast-changing values.
- Decide per file whether it is rarely edited (incident lever) or routinely edited. Routinely edited files need release-grade tests and monitoring. Keep a noisy break-glass path that still runs the tests and annotates the push with failures.

## Watch out for
- Configuration changes are a leading outage trigger, and are often less tested than code.
- Configuration that is itself a program can loop or exhaust memory; isolate evaluation when the author is untrusted.
- Generic templating over YAML is hard for people and tools to analyse.
- A configuration language trades duplication for complexity; adopt it only when scale justifies it.

The 2016 book covers distributing and testing configuration, including hermetic config packages; the 2018 workbook adds design philosophy, states safety properties (gradual, reversible, auto-halting) and recommends existing purpose-built configuration languages over general-purpose scripting ones. Prefer the workbook on language choice.

## Since publication (not from the sources)
In Kubernetes estates, the same ideas map to Git-reconciled Helm or Kustomize, schema validation (for example a chart's values.schema.json), admission policy, and pinned image digests.

## Related
[release engineering](release-engineering.md), [canarying](canarying.md), [testing for reliability](testing-for-reliability.md), [simplicity](simplicity.md), [toil](toil.md)

## Sources
- https://sre.google/workbook/configuration-design/
- https://sre.google/workbook/configuration-specifics/
- https://sre.google/sre-book/release-engineering/
- https://sre.google/sre-book/testing-reliability/

_Created using Anthropic Claude._
