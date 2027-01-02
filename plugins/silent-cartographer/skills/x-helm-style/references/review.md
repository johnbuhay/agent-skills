# Reviewing a chart or chart PR

Order findings by severity: **breaks upgrades or security > wrong behaviour
> maintainability (the map) > style**. Don't pad with style nits.

## Checklist

1. **Contract:** the version is bumped correctly (`upgrades-and-releases.md`
   table). No silent rename or removal of values, resources, selectors or
   the `fullname` output. The default render is unchanged unless the PR says
   why.
2. **Immutable fields** are untouched, or the breaking change comes with a
   major version and an `UPGRADING.md` step.
3. **Values:** each new key is commented (`# --`), in the right section,
   typed, in the schema, and defaulted safely. No secrets and no `latest`.
4. **Templates:** they read like the object. Helpers are used for names,
   labels and the image, with no duplicated rule and no helper maze. Scope
   (`$`), whitespace, `default` on booleans, `quote`, determinism,
   capability gates and `fail` messages are all correct.
5. **Security and reliability:** the defaults in
   `security-and-reliability.md` still hold.
6. **Tests:** new behaviour has enabled, disabled and invalid-input cases.
   The tests failed before and pass now, and the golden diff matches the
   intended change.
7. **The map:** the README was regenerated (not hand-edited), the changelog
   updated, `UPGRADING.md` covers breaking changes, `NOTES.txt` warns about
   deprecated keys, and `MAINTAINING.md` is updated if the routine changed.
8. **Verification report:** says which of zero-values render, lint, render, schema/kubeconform,
   docs drift, `ct lint`, unit, golden, install and upgrade ran, which were
   skipped (and why), and which failed (quoted).

Write each finding as `file:line` + risk or smell + a concrete fix, using the
`software-craftsmanship` vocabulary where it fits (duplicated knowledge,
speculative generality, long template). Say what you did not check.

## Anti-patterns to name

| Anti-pattern | Why it hurts | Fix |
|---|---|---|
| Mega-chart: unrelated workloads behind many `enabled` flags | every change risks everything; nobody owns it | split charts, compose with an umbrella |
| Values mirror: every Kubernetes field exposed | the chart adds no meaning; values are as hard as raw YAML | expose decisions, plus escape hatches |
| Helper maze: helpers calling helpers several levels deep | maintainers cannot see what renders | inline simple YAML; keep helpers for rules |
| Logic in values (`tpl` everywhere) | behaviour hidden in data, untestable | move logic into templates and helpers |
| Template copies per environment | drift between environments | one template, values file per environment |
| Committed `helm template` output that is hand-edited | the chart and the reality diverge | render in CI or GitOps; golden files only for tests |
| `latest` tags, `randAlphaNum` secrets | non-reproducible, rotating secrets on upgrade | appVersion tags or digests; existingSecret |
| Selectors containing version labels | every upgrade fails on an immutable selector | name and instance only |
| CRDs expected to upgrade from `crds/` | silent schema drift | separate CRD chart or operator-managed |
| Tests that only assert "renders" | regressions pass | assert fields, absence and failures |
| Undocumented values, hand-edited README | users guess; docs drift | `# --` on every key, helm-docs in CI |

_Created using Anthropic Claude._
