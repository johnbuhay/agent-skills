---
name: google-terraform-style
description: Write, review and refactor Terraform (HCL) to Google Cloud's Terraform best practices, with HashiCorp's style guide filling gaps - module layout, naming, variables and outputs, version pinning, state, dependencies, safety and testing, adapted for AWS. Use when creating, editing, reviewing or debugging .tf, .tfvars or .tftpl files or a Terraform module. For terragrunt.hcl and other Terragrunt files use x-terragrunt-style.
license: CC-BY-4.0
metadata:
  short_description: Terraform rules from Google's best practices and HashiCorp's style guide
  license_url: https://creativecommons.org/licenses/by/4.0/
  category: Development
---

<!--
Copyright (c) 2026 John Buhay
This work is licensed under the Creative Commons Attribution 4.0 International License.
To view a copy of this license, visit https://creativecommons.org/licenses/by/4.0/
-->

# Terraform style

Google publishes [Terraform best practices](https://cloud.google.com/docs/terraform/best-practices/general-style-structure)
written for Google Cloud. These rules restate them, add [HashiCorp's style guide](https://developer.hashicorp.com/terraform/language/style)
where Google is silent, and say where the two differ. [provenance.md](references/provenance.md) has the detail.

## Precedence

1. What the project already does, and what its state, pipeline and consumers rely on.
2. Google's practices.
3. HashiCorp's style guide.

Do not restyle or rename working code while fixing something else. A renamed resource or module is
destroyed and recreated unless a `moved` block covers it.

## Core rules

1. **Format and validate.** `terraform fmt -recursive`, then `terraform validate`, every change.
2. **Names.** snake_case. Do not repeat the type (`aws_lb.public`, not `aws_lb.public_lb`). The only
   resource of its type in a module is `main`. Units in numeric names (`timeout_seconds`), booleans
   positive (`enable_logs`).
3. **Layout.** `main.tf`, `variables.tf`, `outputs.tf`, `versions.tf`; split by purpose, not one file
   per resource. Scripts in `scripts/`, static files in `files/`, templates in `templates/`.
4. **Variables and outputs.** Every one has a description; every variable has a type. No default for
   environment-specific values. Outputs come from resource attributes, not echoed inputs.
5. **Pinning.** Root modules: `~>` on the minor version, and commit `.terraform.lock.hcl`. Reusable
   modules: minimum or major constraint, and no `provider` or `backend` blocks.
6. **Iteration.** `for_each` for distinct items, `count` for on/off. Keys must be known at plan time.
7. **Dependencies.** By reference. `depends_on` only for hidden ones, with a comment.
8. **State.** Remote, locked, encrypted, one small root per blast radius. Never edit it by hand.
   `sensitive` hides output only; the value is still in state.
9. **Safety.** Plan to a file, review it, apply that file. `prevent_destroy` on stateful resources.
10. **No secrets** in code, `.tfvars` or outputs.

## Writing or changing Terraform

1. Read the module, its callers and `required_version`. Do not use a feature newer than the pinned
   binary (see the version table in [rules.md](references/rules.md)).
2. For a new module, start from [assets/module](assets/module/main.tf).
3. `terraform fmt -check -recursive`, `terraform validate`, then `plan`. Read every destroy and replace.
4. Never run `apply` or `destroy`, or change state, unless the user asks for that action.

## Reviewing

Report in this order: data loss or replacement, security, wrong results, upgrade and pinning risk,
maintainability, layout. Say which findings a `plan` or `validate` reproduced.

| Check | Symptom if wrong |
|---|---|
| Resource or module renamed without `moved` | Destroy and recreate |
| `count` over a list | Removing one item replaces the ones after it |
| `for_each` key from a computed value | "Invalid for_each argument" at plan |
| `provider` block inside a shared module | Module cannot be removed or used with `for_each` |
| Data source reading what another config manages | Hidden ordering between states |
| Authoritative IAM resource | Grants made elsewhere are removed |

## Reference files

| File | Contents |
|---|---|
| [references/rules.md](references/rules.md) | Full rules, AWS notes, differences between sources, version table |
| [references/provenance.md](references/provenance.md) | Sources, what was tested, what was not |
| [assets/module](assets/module/main.tf) | Starting module |

_Created using Anthropic Claude._
