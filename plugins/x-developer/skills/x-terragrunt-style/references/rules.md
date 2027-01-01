# Terragrunt rules

## Layout

```text
live/
  root.hcl               remote_state, provider generation
  <env>/env.hcl          values shared by one environment
  <env>/<region>/<unit>/terragrunt.hcl
```

Keep modules in their own versioned repo where more than one live repo or environment uses them.
A `modules/` directory beside `live/` is fine for a small repo, at the cost of per-ref promotion.

## Configuration

- `include "root" { path = find_in_parent_folders("root.hcl") }`: always name the file.
- Read per-environment values with `read_terragrunt_config(find_in_parent_folders("env.hcl"))`.
- Shared unit settings go in a second include (for example `_env/app.hcl`).
- Use `get_terragrunt_dir()` for relative paths; the working directory is inside the cache.
- `dependency` reads outputs and orders; `dependencies` only orders. Use `skip_outputs = true` when
  only order matters.
- Mock keys must match real output names.
- On 0.42.7, `validate-inputs` needs real outputs unless it is in the mock command list.
- Hooks: a failing `before_hook` stops the run. Keep them to one command, with the logic in a script.
- State: versioned, encrypted S3 with DynamoDB locking (`dynamodb_table`). S3-native
  `use_lockfile` needs newer tooling than Terraform 1.4.2.
- No secrets in `inputs` or `generate` contents.

## Commands: 0.42.7 and current

| Purpose | 0.42.7 | Current docs |
|---|---|---|
| Format | `terragrunt hclfmt --terragrunt-check` | `terragrunt hcl fmt --check` |
| Check inputs | `terragrunt validate-inputs` | `terragrunt hcl validate --inputs` |
| All units | `terragrunt run-all plan` | `terragrunt run --all plan` |
| Rendered config | `terragrunt render-json` | `terragrunt render --json -w` |
| Flags | `--terragrunt-non-interactive` | `--non-interactive` |
| Stay inside the folder | `--terragrunt-ignore-external-dependencies` | default |
| Backend creation | automatic | `--backend-bootstrap` |

The docs do not say which release introduced each new form. Stacks, `feature`, `exclude` and
`errors` blocks are current-docs features; do not assume 0.42.7 has them.

## Version support

The [supported versions page](https://docs.terragrunt.com/reference/supported-versions/) lists
Terraform 1.4 with Terragrunt 0.45.0 or later. The workspace pair (1.4.2 with 0.42.7) is below that,
so upstream does not list it. Raising it is a separate change.

## Across units

- Plan first. Unapplied dependencies fail without mocks.
- Limit with the working directory and `--terragrunt-include-dir` / `--terragrunt-exclude-dir`.
- Check which external dependencies are included before any destroy.
- Do not share `TF_PLUGIN_CACHE_DIR` across parallel runs.
