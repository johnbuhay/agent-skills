# Terraform state and modules

State is the record of what exists, so module boundaries and renames are design decisions.

## Key ideas

- A root module and its state are one blast radius.
- Addresses identify resources; renaming one replaces it unless moved.
- Shared modules describe resources; roots choose providers and backends.
- Anyone who reads state reads every value in it.

## How to apply

- Keep roots small and pin versions.
- Read every destroy and replace in a plan.

## Watch out for

- `count` over a list.
- Treating `sensitive` as encryption.

## Sources

- https://docs.cloud.google.com/docs/terraform/best-practices/root-modules
- https://docs.cloud.google.com/docs/terraform/best-practices/reusable-modules
- https://developer.hashicorp.com/terraform/language/style

_Created using Anthropic Claude._
