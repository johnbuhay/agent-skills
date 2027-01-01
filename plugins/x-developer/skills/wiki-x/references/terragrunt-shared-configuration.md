# Terragrunt shared configuration

Terragrunt removes repetition between roots, which also means one shared file can change many of them.

## Key ideas

- Units stay thin and the root holds what is common.
- Directory paths become state keys.
- Mocks are for planning only.
- Google publishes no Terragrunt guide; this comes from Gruntwork documentation.

## How to apply

- Pin module sources.
- List affected units when a shared file changes.

## Watch out for

- Running across units, which skips approval.
- Using 1.x commands on a 0.x binary.

## Sources

- https://docs.terragrunt.com/features/units/includes/
- https://docs.terragrunt.com/reference/hcl/blocks/dependency/

_Created using Anthropic Claude._
