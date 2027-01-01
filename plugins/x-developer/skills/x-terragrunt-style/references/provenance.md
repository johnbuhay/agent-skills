# Provenance

Google publishes no Terragrunt style guide that is known here. Read 2026-12-25 through a fetching
agent, so some text was summarised. Rules are restated, not copied.

## Sources

- https://docs.terragrunt.com/migrate/cli-redesign
- https://docs.terragrunt.com/migrate/migrating-from-root-terragrunt-hcl/
- https://docs.terragrunt.com/features/units/
- https://docs.terragrunt.com/features/units/includes/
- https://docs.terragrunt.com/features/units/hooks/
- https://docs.terragrunt.com/features/units/runtime-control/
- https://docs.terragrunt.com/features/stacks/
- https://docs.terragrunt.com/reference/hcl/blocks/
- https://docs.terragrunt.com/reference/hcl/blocks/dependency/
- https://docs.terragrunt.com/reference/hcl/blocks/generate/
- https://docs.terragrunt.com/reference/hcl/blocks/remote_state/
- https://docs.terragrunt.com/reference/cli/commands/run/
- https://docs.terragrunt.com/reference/cli/commands/hcl/fmt/
- https://docs.terragrunt.com/reference/cli/commands/hcl/validate/
- https://docs.terragrunt.com/reference/supported-versions/

The approach (precedence, readability, machine checks) follows Google's guides. The docs describe
1.x. Terragrunt is MIT licensed; whether that covers the documentation text is not confirmed.

## Tested on Terragrunt 0.42.7 with Terraform 1.4.2, macOS

`assets/live`: `hclfmt --terragrunt-check`, `validate-inputs` in `app`, and `plan` in `app` and
`consumer` (with the mock). Nothing was applied, so real dependency outputs and `run-all` were not
exercised. `validate-inputs` fails in `consumer` before `app` is applied, because it is not in the
mock command list.

## Not verified

The 1.x commands, the S3 backend, hooks, generate options beyond the backend, and stacks.
