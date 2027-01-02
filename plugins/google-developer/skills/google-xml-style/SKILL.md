---
name: google-xml-style
description: Design, write and review XML document formats and their schemas to Google's XML Document Format Style Guide (lowerCamelCase names, namespaces, elements versus attributes, values, comments, RELAX NG), with current validation and parser-safety notes. Use when designing or reviewing a new XML format or schema (.xsd, .rng, .rnc, .xml), or deciding between elements and attributes, even if Google is not mentioned.
license: CC-BY-3.0
metadata:
  short_description: Design and review XML formats in Google's XML style, with validation notes.
  license_url: https://creativecommons.org/licenses/by/3.0/
  category: Development
---

<!--
Copyright (c) 2026 John Buhay
This work is licensed under the Creative Commons Attribution 3.0 Unported License.
To view a copy of this license, visit https://creativecommons.org/licenses/by/3.0/
-->

# Google XML style

Rules from the [Google XML Document Format Style Guide](https://google.github.io/styleguide/xmlguide.html),
version 1.0 (2008), restated.

## Scope

It is for **designing new, machine-read XML formats**. It does not apply to XHTML, ODF or other
rich-text formats, or to XML generated from protocol buffers, and it does not ask for existing
formats to change.

## Precedence

1. The format or schema you are extending, even where it contradicts the guide. Never rename
   elements in a tool's format (Maven, Android, .NET, plist and so on).
2. The guide.
3. [current-practice.md](references/current-practice.md), which is not from Google.

The guide itself says to break a rule, even a MUST, rather than produce a crude design.

## Core rules

- Reuse or extend an existing format before inventing one.
- Describe the format with a schema, preferably RELAX NG compact syntax.
- Put element names in a namespace, normally the default one. Attributes usually have none.
- Names: lowerCamelCase, ASCII letters and digits, about 25 characters at most; acronyms are words
  (`informationUri`); no invented abbreviations.
- No mixed content. Do not wrap a repeated element in a container that adds nothing.
- Never depend on attribute order. More than about 10 attributes means child elements.
- Prefer enumerations to booleans; a boolean is `true` or `false`, never `1` or `0`.
- Dates in RFC 3339, preferably UTC. Do not invent syntax inside values.
- A simple key and value is an empty element named for the key, with a `value` attribute.
- UTF-8. Two-space indentation if pretty-printed; do not wrap character content.
- No data in comments, no new processing instructions, no custom entities.

## Designing or reviewing

1. Ask whether an existing format would do.
2. Read the schema and sample documents. Match their style when extending.
3. Choose elements or attributes with [design.md](references/design.md).
4. Validate (see current practice), including a document that should be rejected.
5. Report compatibility and safety problems first, then MUST, then SHOULD breaches, naming the rule.

## Reference files

| File | Contents |
|---|---|
| [references/rules.md](references/rules.md) | All rules with their strength |
| [references/design.md](references/design.md) | Elements versus attributes |
| [references/current-practice.md](references/current-practice.md) | Validation, parser safety, tooling (not from Google) |
| [assets/](assets/) | Example document and schemas |

Source licensed CC BY 3.0. Google does not endorse this skill.

_Created using Anthropic Claude._
