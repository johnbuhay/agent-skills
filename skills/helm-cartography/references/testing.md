# Testing charts

The render is the unit under test. Test what users depend on: names, labels,
selectors, security defaults, toggles, `fail` messages, and the default
render staying stable.

## The ladder (cheapest first)

| Step | Catches | Needs |
|---|---|---|
| `helm template` with no values | the defaults render, or `required`/`fail` names what to set | helm |
| `helm lint --strict` with each `ci/*-values.yaml` | syntax, schema violations, chart metadata | helm |
| `helm template` and read it | wrong indentation, empty fields, wrong names | helm |
| `kubeconform -strict -summary` on the render | invalid Kubernetes objects and fields | kubeconform (optional) |
| helm-docs drift check | README out of step with `values.yaml` | helm-docs |
| `ct lint` | missing version bump, yamllint, maintainers | ct, git checkout with the target branch |
| unit tests (helm-unittest or Go terratest) | behaviour per value: toggles, fields, failures | plugin or Go |
| golden renders | any unintended change to the output | helm + diff |
| `ct install` | resources become ready on a real API server | kind + docker |
| upgrade test (install previous version, upgrade) | immutable fields, renamed resources | cluster |
| `helm upgrade --dry-run=server` | admission webhooks, policy, immutable fields | a real cluster, with approval |

`helm lint` does not fail on `required` (lint renders leniently; verified
with Helm 4.3.3), so check `required` and `fail` paths with `helm template`
or unit tests. Always include the zero-values render: a chart either renders its defaults
or fails with a message naming what to set. It must never emit `name: "-"`
or `image: ":"`.

## Choosing a unit-test tool

Use what the repo already uses. For a new repo:

- **helm-unittest** (YAML tests in `charts/x/tests/*_test.yaml`) is the
  easiest for non-Go maintainers to read and extend. Bias towards it when
  the chart's maintainers are not Go developers.
- **Go terratest** (`helm.RenderTemplate` and `helm.UnmarshalK8SYaml` into
  `appsv1.Deployment`) suits repos that already have Go, or that need typed
  assertions across many charts. Follow `go-development` if it is available: table-driven
  tests, one fixture per behaviour, `t.Parallel()`, and helpers in one file.

```yaml
# charts/web/tests/deployment_test.yaml (helm-unittest)
suite: deployment
templates: [deployment.yaml]
tests:
  - it: runs as non-root by default
    asserts:
      - equal:
          path: spec.template.spec.securityContext.runAsNonRoot
          value: true
  - it: uses the digest when set
    set:
      image.digest: sha256:abc
    asserts:
      - matchRegex:
          path: spec.template.spec.containers[0].image
          pattern: "@sha256:abc$"
  - it: requires a host when ingress is enabled
    template: ingress.yaml
    set:
      ingress.enabled: true
    asserts:
      - failedTemplate:
          errorMessage: ingress.host is required when ingress.enabled is true
```

For every behaviour, test three cases: enabled (the field is right),
disabled (the resource is absent), and invalid input (a clear `fail`).
Break the template once to see the test go red; a test that cannot fail is
not a test. Check that every test file is actually picked up by the runner
(naming patterns, Go `_test.go` suffix).

## Golden renders

- Render each `ci/*-values.yaml` to `tests/golden/<case>.yaml`. CI re-renders
  and runs `git diff --exit-code`. Regenerate deliberately
  (`make golden`), and review the diff as the real change.
- Golden files make refactors safe: the diff must be empty.
- Strip non-deterministic lines (`helm.sh/chart` version labels) only if the
  repo accepts that. Otherwise regenerate golden files on every version
  bump.

## CI shape

1. `helm template` with zero values, then `helm lint --strict` with each ci file
2. helm-docs drift check
3. `ct lint --target-branch main`
4. unit tests and golden diff
5. `kubeconform` on the renders
6. `ct install` on kind for changed charts (optional, slower)

Pin tool versions (mise, or action inputs pinned by SHA). Lint workflows
with `actionlint`.

## Reporting

Say exactly which steps ran, which were skipped and why (tool absent, no
cluster), and quote failures. Never say "the chart is fine" from reading
templates alone.

_Created using Anthropic Claude._
