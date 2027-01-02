# Rules

From the [guide](https://google.github.io/styleguide/xmlguide.html), restated. Strength follows
RFC 2119.

## Format and schema

| Strength | Rule |
|---|---|
| Should | Reuse an existing format; create one only with care and wide review |
| Should | Keep required parts of a reused format meaningful; a fixed string is the last resort |
| Should | Express the format in a schema language, RELAX NG compact syntax for preference |
| May | Add Schematron rules; also offer DTD or W3C XML Schema for compatibility |
| Should | One rule per element ("Salami Slice"); short simple schemas may mirror the document |
| Should not | One rule per element type ("Venetian Blind") |
| Should | Supply regular expressions for complex values |

## Namespaces

| Strength | Rule |
|---|---|
| Must | Element names are in a namespace, unless extending a format that has none |
| Should | Use a default namespace; declare namespaces on the root element |
| Should not | Put attribute names in a namespace, unless foreign or meant for foreign use |
| Should | Name namespaces `https://example.com/<unique-name>/<year-created>` |
| Must not | Change a namespace unless meaning changes incompatibly |
| Must not | Use one-letter prefixes; prefixes should be short lower-case ASCII |
| Should | Keep one prefix per URI; use well-known ones such as `xs:` and `dc:` |

## Names, elements and attributes

| Strength | Rule |
|---|---|
| Must | lowerCamelCase for elements, attributes and enumerated values; ASCII letters and digits only |
| Should not | Exceed 25 characters, unless shortening would obscure |
| Must not | Invent abbreviations; published, well-known ones may be used |
| Must | Treat acronyms as words |
| Must not | Mix text and child elements |
| Should not | Add wrapper elements around repeated children |
| Must not | Depend on attribute order, or keep significant line breaks in attributes |
| Should not | Put more than about 10 attributes on an element |
| Must | Allow either quote style on attributes |

## Values

| Strength | Rule |
|---|---|
| Should | Numbers are `xsd:int`, `xsd:long` or `xsd:double` in base 10 (`xsd:integer` if required) |
| Should not | Use booleans; if used, `true` or `false` only |
| Should | RFC 3339 dates, UTC |
| Should not | Embed custom syntax in values (dates, URIs and XPath are fine) |
| Should | State how whitespace is stripped |
| Should | Key-value pair: `<key value="..."/>`, optional `unit`, SI units |
| May | For unbounded keys, a generic element with `key`, `value`, `unit`, `scheme`; document the keys |
| Must | Encode binary data as Base64; line breaks may be omitted; large data is better linked |
| May | Mark it with `xsi:type="xs:base64Binary"` |

## Documents

| Strength | Rule |
|---|---|
| Should | UTF-8 |
| Must not | Create processing instructions except for purely local conventions |
| Should not | Use redundant whitespace in tags; break long start-tags after an attribute |
| May | Indent by two spaces; do not wrap elements holding character content |
| Must not | Carry data in comments; public documents should have none |
| Should | Place comments in the prolog or in elements with child elements, spaced inside |
| Must not | Require or forbid CDATA sections or either quote style |
| Must not | Use entity references beyond `&amp; &lt; &gt; &quot; &apos;`; prefer real characters |

Parsers must not rely on layout. Use a real XML parser.

_Created using Anthropic Claude._
