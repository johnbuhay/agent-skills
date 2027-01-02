# Chart design

## How the craftsmanship rules apply to charts

| Principle | In a chart |
|---|---|
| Passes the tests first | Write the fixture values and the failing render assertion before the template. The render is the unit under test. |
| Reveals intention | Named templates say what they compute (`app.image`, `app.selectorLabels`), and values are named for the user's concern, not the Kubernetes field. |
| No duplicated knowledge | One helper per rule that must never diverge (names, labels, selectors, image ref). Plain YAML that merely looks alike stays plain. |
| Fewest elements (YAGNI) | Do not template a field until someone needs to change it. A `values.yaml` that mirrors the whole API is a smell. |
| Single responsibility | One chart is one deployable concern. An app and its database, or an operator and its CRs, are separate charts composed by an umbrella chart. |
| Dependency inversion | Consumers depend on the values contract, which the chart owns. Nest a subchart's values under its key and document only what you support. |
| Acyclic, stable dependencies | No dependency cycles. Library charts change less often than the charts that use them. |
| Boy Scout, within scope | Leave touched templates cleaner, but never rename values or resources in a fix. That is a breaking change. |

## Chart.yaml

```yaml
apiVersion: v2
name: web
description: Stateless HTTP service with optional ingress and autoscaling.
type: application          # or library: helpers only, renders nothing
version: 1.4.0             # chart SemVer; bump on every change
appVersion: "2.7.1"        # packaged software version; quoted string
kubeVersion: ">=1.29.0-0"  # the -0 lets pre-release cluster versions (EKS) match
home: https://github.com/<owner>/<repo>
sources: [https://github.com/<owner>/<repo>/tree/main/charts/web]
maintainers:
  - name: platform-team
    url: https://github.com/orgs/<org>/teams/platform
annotations:
  artifacthub.io/changes: |
    - kind: added
      description: topologySpreadConstraints value
```

- Maintainers are teams, not individuals, so the chart survives people
  moving on.
- `artifacthub.io/changes` (or a `CHANGELOG.md`) is the per-version change
  log. Pick one per repo and say which in `MAINTAINING.md`.

## Values design

- Use camelCase keys, nested by concern (`image.repository`,
  `ingress.hosts`), flat where nesting adds nothing. Group them with
  `# @section` comments in the order a user needs them: image, workload,
  networking, security, scheduling, observability, escape hatches.
- Every key gets a `# --` comment that says what it does and when you would
  change it, not just a restated name.
- Prefer maps over lists when users may override one entry
  (`env: {LOG_LEVEL: info}` merges across values files; lists replace
  wholesale). Use lists only when order matters, or when the Kubernetes
  shape is a list the user copies verbatim (`tolerations`).
- Types are strict: booleans are booleans and numbers are numbers. Quote
  strings that look like numbers or booleans (`"1.20"`, `"on"`).
- Feature toggles are `<feature>.enabled: false`, with the feature's
  settings nested beside the flag.
- The image block is `repository`, `tag` (empty means `.Chart.AppVersion`),
  optional `digest`, and `pullPolicy`. Prefer `cgr.dev/chainguard/...` in
  defaults and examples when an equivalent exists.
- Secrets: `existingSecret` plus key names, or integration with an external
  secret operator. Never a password default, and never a generated secret
  without `lookup`.
- Escape hatches that earn their place: `extraEnv`, `extraEnvFrom`,
  `extraVolumes`, `extraVolumeMounts`, `podAnnotations`, `podLabels`,
  `nodeSelector`, `tolerations`, `affinity`, `topologySpreadConstraints`,
  `resources`, `extraObjects` (a raw list, rendered with `tpl` only if
  documented). Name each one once, and document that it is passed through
  verbatim.
- Environment overrides are values files (`values-prod.yaml`) in the
  deploying repo, never copies of templates.

## values.schema.json

- Ship one for any chart with more than a handful of values. It turns typos
  and wrong types into `helm lint`/`install` errors.
- Cover types, `enum`, `minimum`, `required`, and `pattern` for names and
  hosts. Pass-through objects (`resources`, `affinity`) are
  `"type": "object"` without deeper modelling.
- `additionalProperties: false` catches typos on chart-owned objects, but
  never set it at the root when there are subcharts or `global`. Leave
  escape-hatch objects open.
- Keep the schema next to `values.yaml` and update both in the same commit.
  The review checklist asks for this.

## Dependencies

- Pin exact versions or a tight range. Commit `Chart.lock`, never commit
  `charts/*.tgz`, and run `helm dependency update` in CI.
- Every optional dependency gets a `condition: <name>.enabled`. Use
  `alias` to install a subchart twice. Use `import-values` sparingly; it
  hides where values come from.
- Prefer OCI registries (`oci://...`) for new work.
- Document in `MAINTAINING.md` how to bump a dependency and which values
  you override.

## Library and umbrella charts

- A **library chart** (`type: library`) holds shared helpers for several
  charts in one repo or org. It earns its place when three or more charts
  copy the same helpers. Version it carefully: every consumer re-renders
  when it changes.
- An **umbrella chart** composes several charts for one environment or
  product. It holds values and wiring only, no templates of its own beyond
  glue.
- Don't build a "mega-chart" that deploys unrelated things behind many
  `enabled` flags.

## CRDs

- Helm installs `crds/` once and never upgrades or deletes those files.
  For CRDs that evolve, ship them in a separate chart (templates with
  `helm.sh/resource-policy: keep`), or have the operator manage them, and
  document the upgrade step in `UPGRADING.md`.
- Gate custom resources on
  `.Capabilities.APIVersions.Has "group/version/Kind"` so the chart renders
  on clusters without the CRD.

_Created using Anthropic Claude._
