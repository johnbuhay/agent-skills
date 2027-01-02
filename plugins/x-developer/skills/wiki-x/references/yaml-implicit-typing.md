# YAML implicit typing

YAML parsers disagree about what unquoted text means, so quote anything whose type could be read two ways.

## Key ideas

- YAML 1.1 and 1.2 type `no`, `010` and `22:30` differently.
- The consumer's parser decides, not the file.
- Valid syntax does not mean the intended structure.

## How to apply

- Quote versions, leading zeros and country codes.
- Check types with the consuming tool.

## Watch out for

- Duplicate keys that pass silently.
- Building YAML from strings.

## Sources

- https://yaml.org/spec/1.2.2/
- https://yamllint.readthedocs.io/en/stable/rules.html

_Created using Anthropic Claude._
