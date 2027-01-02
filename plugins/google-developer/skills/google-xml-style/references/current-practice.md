# Current practice (not from Google)

The guide is dated 2008 and says nothing about parser security or tools. These notes are additions.

## Validation

```bash
xmllint --nonet --noout document.xml
```

```bash
xmllint --nonet --noout --relaxng schema.rng document.xml
```

```bash
xmllint --format document.xml
```

- `xmllint` (libxml2) reads RELAX NG in XML syntax (`.rng`), not the compact syntax (`.rnc`). Trang
  (https://relaxng.org/jclark/) converts between them; it was not installed or run here.
- A schema that accepts your good example proves little. Keep examples that must fail too.
- W3C XML Schema: `xmllint --schema schema.xsd`. Schematron needs separate tooling.
- `--format` rewrites whitespace. Compare before committing it over a hand-written file.

## Untrusted XML

Follow https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html:

- Reject DTDs where the parser allows; otherwise disable external entities and DTD loading and limit
  entity expansion.
- With libxml2, do not use `--noent` or `XML_PARSE_NOENT` on untrusted input: it substitutes
  entities, including ones that read local files. Do not enable DTD loading either.
- `--nonet` blocks network access only. It does not stop local file reads.
- Check your language's parser; defaults differ by library and version.
- Limit document size and depth.

## Choosing XML at all

Tim Bray's [Don't Invent XML Languages](https://www.tbray.org/ongoing/When/200x/2006/01/08/No-New-XML-Languages),
linked by the guide, argues that new formats cost far more than expected. For new interfaces, also
weigh JSON or protocol buffers against what consumers already read.

## Tested

On macOS with libxml 2.9.13 (2026-12-24): the example validates with `library.rng`; a wrong
enumeration, date or namespace is rejected; a newline in an attribute reads as a space;
`--format` indents two spaces; `--noent` expanded a local-file entity while the default printed
nothing. `library.rnc` was not validated, and no newer libxml2, Trang or Jing was tried.

_Created using Anthropic Claude._
