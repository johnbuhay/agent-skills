---
name: x-terragrunt-style
description: Write, review and refactor Terragrunt configuration in the manner of Google's style guides - precedence, thin units, one root config, pinned module sources, safe dependency mocks and careful run-all, with old (0.x) and new CLI forms. Google publishes no Terragrunt guide; these are house rules built from Gruntwork's documentation. Use when creating, editing, reviewing or debugging terragrunt.hcl, root.hcl, terragrunt.stack.hcl or a live infrastructure repo.
license: MIT
metadata:
  short_description: Terragrunt rules in the Google style-guide manner (not a Google guide)
  category: Development
---

# Terragrunt style, in the Google manner

**Google publishes no Terragrunt style guide** (none is known; no exhaustive search was made).
These are house rules that borrow the approach of Google's guides and take their substance from the
[Terragrunt documentation](https://docs.terragrunt.com/). Never call a rule here "Google's".
[provenance.md](references/provenance.md) says where each comes from.

## Precedence

1. What the repo already does, and the Terragrunt version it pins.
2. The rules here.
3. For module code (`.tf`), the `google-terraform-style` skill.

## Check the version first

Run `terragrunt --version`. The online docs describe 1.x; this workspace pins **0.42.7**, where
commands differ. See the table in [rules.md](references/rules.md). Do not write a command or
attribute without knowing the pinned version has it.

## Core rules

1. **Units are thin.** `include`, `terraform.source`, `dependency`, `inputs`. No resources.
2. **One root config** holds `remote_state` and provider generation. Name it `root.hcl` in new
   repos; do not rename an existing one as a side effect.
3. **State keys** come from `path_relative_to_include()`. Moving a unit directory changes its key.
4. **Pin sources** to a tag or commit (`?ref=v1.2.0`), and promote the same ref across environments.
5. **Mocks** always set `mock_outputs_allowed_terraform_commands`, without `apply` or `destroy`.
6. **Generate** with `if_exists = "overwrite_terragrunt"`.
7. **Commit** `.terraform.lock.hcl`; ignore `.terragrunt-cache/`.
8. **Run across units deliberately.** It skips the approval prompt on apply and destroy. Plan first
   and limit the scope.

## Writing or changing

1. Read the unit, every file it includes and reads, and the CI that runs it.
2. For a new repo, start from [assets/live](assets/live/root.hcl).
3. Verify: format check, `validate`, then `plan` in the changed unit (commands in rules.md).
4. A change to a shared include affects every unit that reads it: list them in the report.
5. Never apply, destroy or bootstrap a backend unless the user asks for that action.

## Reviewing

Report in this order: wrong state or wrong account, destructive scope, unpinned source, mocks that
can reach apply, dependency errors, duplication, layout.

| Check | Symptom if wrong |
|---|---|
| Unit directory moved | New empty state key; plan creates everything again |
| Mocks allowed for all commands | Fake values applied to real resources |
| `source` without `ref=` | Same code gives different plans over time |
| Destroy across units with external dependencies | Destroys outside the folder |
| Literal account or region in a unit | A copy for another environment hits the wrong one |

## Reference files

| File | Contents |
|---|---|
| [references/rules.md](references/rules.md) | Full rules, layout, old and new commands |
| [references/provenance.md](references/provenance.md) | Sources, what was tested, what was not |
| [assets/live](assets/live/root.hcl) | Starting layout |
| `wiki-x` skill, `index.md` (if installed) | Going deeper: shared configuration, the DRY/live repository pattern |

_Created using Anthropic Claude._
