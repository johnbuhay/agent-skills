# YAML anchors, aliases and merge keys

An anchor (`&name`) marks a node, an alias (`*name`) reuses it verbatim, and a merge key (`<<:`) blends a mapping's keys into another mapping — three distinct reuse mechanisms that look similar and fail differently when misused.

## Key ideas

- An alias is not a reference to live data that updates later; it's a copy of whatever the anchor pointed to at parse time, resolved once when the document loads.
- A merge key says "take this mapping's keys and fold them into mine, letting my own keys win on conflict" — it only works on mappings, and parsers vary in how they handle merging more than one anchor or overriding a merged key with another alias.
- Merge keys were never part of the core YAML 1.1/1.2 specification; they're a widely implemented but technically unofficial extension (the "merge key language-independent type" from the original YAML types repository), so a strict or alternate-language parser may not support them at all.
- Anchors and aliases are commonly used to avoid repeating a block (a common set of environment variables, a common Kubernetes `resources:` block) across many documents or keys in one file, which is exactly the kind of duplicated-knowledge problem DRY targets, applied to config instead of code.
- Because an alias is resolved at parse time, editing an anchor's content changes every place that aliases it — which is the DRY win, but also means a reader who doesn't notice the alias can be confused about why a value they see came from somewhere else in the file.

## How to apply

1. Use an anchor/alias pair when the same block appears three or more times with identical content (the same rule of three used for code abstractions) — not for two occurrences, where the indirection costs more than it saves.
2. Put the anchor definition near the top of the file or in an obviously named "defaults" or "anchors" section, so a reader can find what `*name` expands to without searching the whole document.
3. Use a merge key (`<<: *defaults`) when you need most of a mapping's keys from a shared block but want to override a few — this is more readable than aliasing the whole mapping and then separately overriding keys after the fact.
4. Before relying on merge keys in a new context (a new CI system, a new templating layer), confirm the actual parser in use supports them; several common YAML consumers (strict-mode parsers, some templating tools) do not.
5. When a tool's own schema already provides a native reuse mechanism (Kubernetes Kustomize patches, Helm's `{{ include }}`, GitHub Actions' reusable workflows), prefer that over a hand-rolled YAML anchor, since the tool's reuse mechanism is validated against its own schema and anchors are not.

## Watch out for

- Expecting an alias to behave like a pointer that reflects later changes to the anchor within the same processing pass — in most pipelines the document is fully parsed once, so there is no "later."
- Anchors scoped only within a single YAML document (a single `---`-delimited block); they cannot be referenced across files or across documents in a multi-document stream without the tool reading and merging them itself.
- Nesting merge keys several levels deep until it's genuinely hard to trace which anchor contributed which final key — if you can't say in one sentence where a value in the merged result came from, the reuse has gone further than it should.

## Related

- [yaml-implicit-typing](yaml-implicit-typing.md)
- [declarative-config-as-code](declarative-config-as-code.md)

## Sources

- YAML 1.2.2 specification — <https://yaml.org/spec/1.2.2/>
- "Merge Key Language-Independent Type" (yaml.org types repository) — <https://yaml.org/type/merge.html>

_Created using Anthropic Claude._
