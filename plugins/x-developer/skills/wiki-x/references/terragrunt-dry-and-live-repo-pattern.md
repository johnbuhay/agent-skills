# Terragrunt's DRY/Live repository split

Gruntwork's recommended Terragrunt layout keeps reusable Terraform modules in one repository and the actual, environment-specific configuration that deploys them in another, so a module's logic and an environment's facts never get tangled in the same file.

## Key ideas

- The "modules" repository holds generic, reusable Terraform: no hardcoded account IDs, environment names, or region lists — it accepts everything environment-specific as an input variable.
- The "live" repository holds one `terragrunt.hcl` per deployed unit (an environment's instance of a module), each pinning a module source and version and supplying that unit's actual inputs.
- `generate` blocks let a root `terragrunt.hcl` inject common Terraform configuration (provider blocks, backend blocks) into every unit without copying that text into each one, which is the main DRY mechanism beyond `include`.
- `dependency` blocks let one unit read another unit's outputs (a VPC's subnet IDs, say) without the consuming unit needing to know how to compute them, forming an explicit, Terragrunt-tracked dependency graph across units.
- `run-all` operates across a set of units in dependency order, but an apply across many units at once is also how one mistake reaches far more of the estate than intended, which is why it is treated with caution in this workspace's own safe-change practice.
- Module versioning matters especially here: because many live units can reference the same module source, an unpinned or loosely pinned module version turns one module edit into an uncontrolled multi-environment change.

## How to apply

1. When adding a new environment or region, create a new unit in the live repository rather than parameterizing an existing unit with conditionals — one unit per deployment keeps the state and the blast radius of a change both legible.
2. Before editing a shared module, check out every live unit that pins it (or an unpinned/`ref=main` pin) and treat the edit as changing all of them, not just the one you're about to apply.
3. Prefer `dependency` blocks over hardcoding another unit's known outputs — if the dependency changes its outputs, the consuming unit's `plan` will surface that, instead of silently drifting.
4. Use `generate` for provider and backend boilerplate that every unit needs, so a provider version bump is a one-line root change, not a search-and-replace across every unit.

## Watch out for

- Letting `run-all plan`/`run-all apply` become routine for a large unit set: read every plan in the batch, not just the aggregate exit code, since Terragrunt will apply everything that plans clean even if one unit's plan is a surprise.
- Module sources pinned to a branch (`ref=main`) instead of a tag or commit SHA, which silently changes what every live unit referencing it gets on its next `init`.
- Deep `dependency` chains across many units turning a small change into a long, hard-to-reason-about apply order; keep the dependency graph as shallow as the actual infrastructure allows.

## Related

- [terraform-state-and-modules](terraform-state-and-modules.md)
- [terragrunt-shared-configuration](terragrunt-shared-configuration.md)
- [declarative-config-as-code](declarative-config-as-code.md)

## Sources

- Terragrunt documentation, "Units" and "Includes" — <https://docs.terragrunt.com/features/units/includes/>
- Terragrunt documentation, "Dependencies" — <https://docs.terragrunt.com/reference/hcl/blocks/dependency/>
- Gruntwork, "Terraform and Terragrunt reference architecture" (DRY/live repository pattern, as commonly documented by Gruntwork's published Terragrunt guidance)

_Created using Anthropic Claude._
