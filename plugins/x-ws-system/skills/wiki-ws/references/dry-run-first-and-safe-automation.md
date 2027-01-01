# Dry-run-first and safe automation

A script that moves, deletes or overwrites anything should default to only showing what it would do, and require a separate, explicit flag to actually do it — the automation equivalent of reading a Terraform plan before applying it.

## Key ideas

- Defaulting to dry-run (rather than defaulting to act, with a `--dry-run` opt-in) means the safe behavior is also the accidental behavior: forgetting a flag produces a report, never damage.
- The gap between "toil" — manual, repetitive, automatable work with no lasting value of its own — and a script that does that work unattended is trust; a dry-run mode is how a script earns that trust incrementally instead of being trusted blind on day one.
- Idempotency and dry-run reinforce each other: a script safe to re-run and safe to preview can be run as often as needed to build confidence, rather than being a single, nerve-wracking live-fire exercise.
- The most dangerous operations (irrecoverable deletes, anything touching another person's data or a shared/archived location) deserve a second, harder-to-trigger gate beyond the ordinary act flag — an explicit `--yes`, a typed confirmation, or a step that is simply never automated at all.
- A script's failure mode matters as much as its success mode: exiting non-zero on any unexpected state, rather than guessing and continuing, keeps a partially-wrong run from compounding into a badly-wrong one.

## How to apply

1. Write the reporting/preview code path first, and make it the default when no act flag is given.
2. Gate the actual mutating path behind an explicit flag (`--yes`, `--apply`, `--force`) that a human chooses deliberately, not one bundled into a default "just do it" invocation.
3. For the smallest number of truly irreversible operations, add a second confirmation step distinct from the act flag, and never let a config file or environment variable supply it silently.
4. Make every run's dry-run output specific enough (which item, what action, why) that a human reviewing it can actually catch a mistake, not just "N items would be affected."

## Watch out for

- A dry-run mode that diverges in logic from the real path (different code computing "what would happen" versus "what did happen"), which lets the preview and the actual behavior quietly drift apart.
- Treating "has a `--dry-run` flag" as sufficient safety while still defaulting to the mutating behavior when the flag is omitted — the default is the actual safety property, not the flag's existence.
- Automating the confirmation step itself (a wrapper script that always passes `--yes`) once the dry-run output becomes routine to skim; the whole point is a human reads it before a destructive action proceeds.

## Related

- [cli-tool-repair-and-python-venv-hygiene](cli-tool-repair-and-python-venv-hygiene.md)
- [profile-driven-config-for-reusable-tooling](profile-driven-config-for-reusable-tooling.md)
- [docs-as-code-progress-and-decisions-logs](docs-as-code-progress-and-decisions-logs.md)

## Sources

- *Site Reliability Engineering*, Google / Betsy Beyer, Chris Jones, Jennifer Petoff, Niall Richard Murphy (O'Reilly, 2016) — the toil chapter's framing of automation as something that must be trusted incrementally, and the broader "change management" chapter's emphasis on progressive, reviewable rollout over irreversible, all-at-once action.
- *The Site Reliability Workbook*, Google (O'Reilly, 2018) — practical guidance on building confidence in automation before granting it unattended authority over production state.

_Created using Anthropic Claude._
