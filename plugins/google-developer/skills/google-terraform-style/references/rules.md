# Terraform rules

[G] Google, [H] HashiCorp, [ours] a choice made here.

## Format and files

- Two-space indent, aligned `=`, arguments before blocks, `#` comments. [H]
- `count`/`for_each` first; `lifecycle` then `depends_on` last. [H]
- At most one ternary per line; move logic into named `locals`. [G]
- Use `locals` sparingly. [G, H]
- Module root holds `.tf` files and repo metadata; other docs in `docs/`, examples in `examples/`. [G]
- Keep long documents out of HCL: `file()` or `templatefile()`. [G]
- Version block in `versions.tf` [G]; HashiCorp calls it `terraform.tf`. Keep the project's name.
- Variables and outputs alphabetical. [H]

## Variables and outputs

- Argument order: `type`, `description`, `default`, `sensitive`, `validation`. [H]
- Expose a variable only when someone needs to change it. [G]
- Adding a variable with a default is compatible; removing one is not. [G]
- Document outputs; generate module docs with `terraform-docs`. [G]

## Modules and roots

- Shared modules declare `required_providers` but configure no provider or backend. [G]
- Give every resource in a shared module at least one output, and accept a map of tags. [G]
  (Google says labels; on AWS use `tags`. [ours])
- Keep each root small: under 100 resources, ideally a few dozen. [G]
- One directory per environment with the default CLI workspace only. [G] HashiCorp uses one HCP
  Terraform workspace per environment instead, a different thing from CLI workspaces.
- Version module releases with SemVer tags. [G]
- Local child modules in `modules/<name>`, private unless documented. [G]

## Dependencies and sharing

- Reference attributes known after apply (ids), not input names, so ordering is real. [G]
- Between your own configurations, read remote state outputs, not data sources. [G] HashiCorp
  prefers `tfe_outputs` or provider data sources, to avoid sharing state.
  Read access to a state file grants every value in it: publish only what consumers need. [ours]
- Data sources are for things Terraform does not manage. [G]

## AWS notes [ours, applying Google's intent]

- Backend: S3 with versioning, encryption, restricted access and locking.
- CI credentials by role assumption or OIDC federation, never long-lived keys.
- IAM: `aws_iam_role_policy_attachment` adds one grant. `aws_iam_policy_attachment` and
  `aws_iam_role_policy_attachments_exclusive` take over and remove others.
- Use `default_tags` in the root provider configuration.

## Operations and testing

- A pipeline applies a saved plan after approval. [G]
- Avoid provisioners; bake images instead. [G]
- Google discourages `import` without approval. [G] Importing with a reviewed plan is often safer
  than recreating a live AWS resource; say which you chose. [ours]
- Test cheapest first: `fmt`, `validate`, lint, then real resources in an isolated account with
  random names and guaranteed cleanup. [G]
- Branching: Google uses a branch per environment for directly deployed roots [G]; HashiCorp keeps
  `main` as the truth for all environments. [H] Prefer `main` plus directories. [ours]
- Review version pins on a schedule. [G]

## Minimum versions

From general knowledge, not the style pages. Check the changelog before relying on one.

| Feature | Terraform |
|---|---|
| `moved` | 1.1 |
| `precondition`, `postcondition` | 1.2 |
| `optional()` attributes | 1.3 |
| `terraform_data` | 1.4 |
| `import` blocks, `check` blocks | 1.5 |
| `terraform test` | 1.6 |
| `removed` blocks | 1.7 |

This workspace pins 1.4.2 in `mise.toml`, so the last three rows are not available. [ours]
