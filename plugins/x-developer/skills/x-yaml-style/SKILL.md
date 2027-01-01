---
name: x-yaml-style
description: Write, review and debug YAML so it parses as intended - quoting and implicit types, block scalars, indentation, anchors, multiple documents and linting, for Kubernetes manifests, Helm values, GitHub Actions and CI config. House rules from research, not a published style guide. Use when creating, editing, reviewing or debugging .yaml or .yml files. For Helm templates use helm-cartography, which takes precedence for charts.
license: MIT
metadata:
  short_description: House YAML rules, from the YAML spec, yamllint and tool documentation
  category: Development
---

# YAML style (house rules)

**This is not a published style guide.** Google lists none for YAML. These rules come from the
[YAML 1.2.2 specification](https://yaml.org/spec/1.2.2/), yamllint, tool documentation and our own
judgement; [provenance.md](references/provenance.md) separates them. The `x-` prefix marks that.

## Precedence

1. What the consuming tool requires (its schema and its parser).
2. What the repo already does, including its yamllint or Prettier config.
3. The rules here.

Do not reformat a whole file while changing one value.

## Core rules

1. **Quote strings that could be read as something else:** `yes no on off y n`, `null ~`, numbers,
   versions (`"1.20"`), leading zeros (`"0755"`), times (`"22:30"`), dates, empty string.
2. **Booleans are `true` and `false` only.**
3. **Plain otherwise.** Double quotes when quoting; single quotes for regexes and backslashes.
4. **Two spaces, never tabs.** Keep the file's existing list indentation.
5. **Multi-line text:** `|` keeps newlines, `>` folds them, add `-` to drop the final newline.
6. **No duplicate keys.** Parsers differ: some silently keep the last.
7. **Anchors sparingly,** and only where the consumer supports them. `<<` merge is not in YAML 1.2.
8. **Comments say why.** Anything a program needs belongs in a key.
9. **No secrets** in plain YAML.
10. **Never build YAML by string concatenation;** use a serialiser, `yq`, or `toYaml` in Helm.

## Writing or changing

1. Find out what reads the file and which YAML version its parser follows.
2. Change only what is needed; keep comments, order and quoting style.
3. Check the syntax (`yq '.' file.yaml`), then lint if the repo has a config.
4. Check meaning with the consumer: `kubectl apply --dry-run=server`, `helm template`, `actionlint`.
5. Where a type matters, confirm it: `yq '.path | tag' file.yaml`.

## Reviewing

Report in this order: wrong types or values, lost data (duplicates, bad indentation), secrets,
tool-specific errors, readability.

| Check | Symptom if wrong |
|---|---|
| Unquoted `no`, `on`, `yes` | Becomes a boolean on YAML 1.1 parsers |
| Unquoted `1.20` | Becomes 1.2 |
| Unquoted `22:30` | Becomes 1350 on YAML 1.1 parsers |
| Key repeated in a mapping | Earlier value silently dropped |
| List item indented under the wrong key | Valid YAML, wrong structure |
| `>` used for a script | Lines joined, script breaks |

## Reference files

| File | Contents |
|---|---|
| [references/rules.md](references/rules.md) | Types by parser, block scalars, tool notes |
| [references/provenance.md](references/provenance.md) | Sources, what was tested, what was not |
| [assets/example.yaml](assets/example.yaml) | Worked example |
| [assets/.yamllint.yaml](assets/.yamllint.yaml) | Starting lint config for new repos |
| `wiki-x` skill, `index.md` (if installed) | Going deeper: implicit typing, anchors/aliases/merge keys |

_Created using Anthropic Claude._
