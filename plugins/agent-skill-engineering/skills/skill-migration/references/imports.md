# Import contract

Use a trusted agent-skills checkout. The portable inspector needs Node 22+.
Staged link validation also requires Python 3.11+.
Run `npm ci --ignore-scripts` and `make migration-doctor` in the checkout.
Review source files and licensing before applying. Never run source scripts.
The inspector permits 1,024 entries, 16 levels, 8 MiB per file and 64 MiB
total. Use `node scripts/skill-import.mjs inspect --metadata-only` with
SOURCE exported to omit content flags. Each flag lists at most 12 lines.

## Plan and apply

Export SOURCE pointing to one directory containing SKILL.md. Use
`make plan-import` or the read-only alias `make import-skill`. Set PLUGIN
and AGENT to optional slugs. Review the plan. Use `make apply-import` with
the same options to validate a staged copy and apply changes. Existing
agent and manifest content remains locally owned. Inspect package diffs
and bump versions for changed existing plugins.

## Repeat imports

Commit manifests/imports/<name>.json with the canonical changes. It records
source and imported digests (including executable status), resource mappings,
adaptations, approved exclusions and component names. Keep local reports
and recovery files under ignored .migrations/. A fresh clone can use the
tracked receipt. Do not commit absolute paths or credentials.

Audit with `make audit-skill`. Upstream-only changes update untouched files.
The report distinguishes unchanged files, recorded adaptations (`adapted`)
and newer destination edits (`localModified`). Applying accepts local edits
into the next receipt. Review these before applying. Local adaptations
survive unchanged input. Missing components, concurrent edits
and upstream deletions block writes. To merge concurrent changes, save the local
patch, reconcile with the upstream file and review the resulting receipt.
To acknowledge reviewed deletions, preview with
`node scripts/skill-import.mjs import --accept-deletes` and repeat with
`--apply`. Adapted files cannot be deleted by this command. Preserve or
move their contents manually before confirming removal. Inspect obsolete
generated copies before removing them and rebuilding.

Use a clean branch and one writer. Apply stages the composition, checks links in all skill Markdown files, replaces
files individually, writes the receipt last and rolls back ordinary failures.
After interruption inspect the diff and .migrations/transaction-* journal
and backups before retrying. A power loss can interrupt rollback.

## Benchmark

Use `make benchmark-migration` with the same variables. Five fresh directories
measure CLI scan, first apply, repeat apply and audit. With five samples p95
is the maximum. Peak RSS covers the largest individual child process.
Optional USAGE_FILE points to client JSON with the matching workload digest,
model, input_tokens, cached_tokens, output_tokens, billed_usd, requests,
total_elapsed_ms, validation_failures, review_findings, retries and
coverage_percent. Missing measurements stay null. Compare like-for-like
runs only. Inspection bytes exclude follow-up reading and model calls.

Run from a Git clone. Save JSON outside the tracked tree and set BASELINE_FILE
to that report for a compatible rerun. Positive median changes indicate slower
runs. The cold and warm labels describe destination state. Each step starts a
new CLI process and shares OS caches. The first timing includes staged
validation. The migration timing subtracts that validation per sample.
Commit and dirty state identify the checkout. Compare clean commits for
reproducible results.
