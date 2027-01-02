# Templates

A template should read like the object it produces. A maintainer who knows
Kubernetes YAML but not Go templates should be able to follow it.

## Readability rules

- One resource kind per file, named for the kind (`deployment.yaml`,
  `service.yaml`, `poddisruptionbudget.yaml`). Optional resources start with
  their guard on the first line:

```yaml
{{- if .Values.podDisruptionBudget.enabled }}
apiVersion: policy/v1
kind: PodDisruptionBudget
...
{{- end }}
```

- Keep the YAML literal. Template only the values that vary. A reader should
  see `apiVersion`, `kind` and the structure at a glance.
- Helpers are for rules that must never diverge: `name`, `fullname`,
  `chart`, `labels`, `selectorLabels`, `serviceAccountName`, `image`. Each
  helper has a one-line comment saying what it returns. Avoid helpers that
  call helpers that call helpers; two levels is the limit for readability.
- Prefix helpers with the chart name (`web.fullname`) to avoid collisions
  with subcharts. Use `include` (it pipes), never `template`.
- Validation lives at the top of the file that needs it, or in one
  `_validate.tpl` included from `NOTES.txt`. Use `fail` messages that name
  the value to set: `fail "ingress.host is required when ingress.enabled is true"`.
  Tests assert on these messages, so keep them stable.

## Standard helpers

```yaml
{{/* Full resource name: release-chart, truncated to 63 chars (DNS label). */}}
{{- define "web.fullname" -}}
{{- if .Values.fullnameOverride -}}
{{- .Values.fullnameOverride | trunc 63 | trimSuffix "-" -}}
{{- else -}}
{{- $name := default .Chart.Name .Values.nameOverride -}}
{{- if contains $name .Release.Name -}}
{{- .Release.Name | trunc 63 | trimSuffix "-" -}}
{{- else -}}
{{- printf "%s-%s" .Release.Name $name | trunc 63 | trimSuffix "-" -}}
{{- end -}}
{{- end -}}
{{- end -}}

{{/* Selector labels: immutable once installed. Never add to these. */}}
{{- define "web.selectorLabels" -}}
app.kubernetes.io/name: {{ include "web.name" . }}
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end -}}

{{/* Image reference: repository:tag or repository@digest. */}}
{{- define "web.image" -}}
{{- if .Values.image.digest -}}
{{- printf "%s@%s" .Values.image.repository .Values.image.digest -}}
{{- else -}}
{{- printf "%s:%s" .Values.image.repository (.Values.image.tag | default .Chart.AppVersion) -}}
{{- end -}}
{{- end -}}
```

Common labels add `helm.sh/chart`, `app.kubernetes.io/version` and
`app.kubernetes.io/managed-by` to the selector labels, plus
`app.kubernetes.io/part-of` and `component` where they help.

## Pitfalls that break real charts

- **`default` swallows false.** `default true .Values.x` cannot be turned
  off, because `false`, `0`, `""` and `{}` all count as unset. For booleans
  use `ternary`, or check `hasKey`:
  `{{- if (hasKey .Values "x" | ternary .Values.x true) }}`. Simpler: default
  the key in `values.yaml` and use it directly.
- **Scope.** `with` and `range` rebind `.`. Use `$` for the root
  (`$.Release.Name`) inside them.
- **Whitespace.** Use `{{-`/`-}}` on purpose. Use `nindent` for blocks, and
  `toYaml . | nindent N` for pass-through maps. Read the render and look for
  stray blank lines and wrong indentation.
- **Coercion.** `quote` anything YAML could reinterpret. Numbers from
  values arrive as float64, so use `int` before `printf "%d"`.
- **Mutating values.** `set` on a `.Values` map changes it for every later
  template. `deepCopy` first.
- **`lookup`** returns empty under `helm template` and `--dry-run=client`.
  Code using it must still render, and tests cannot rely on it.
- **`tpl`** renders user strings as templates. Allow it only on documented
  fields, never on untrusted input.
- **Capabilities.** Gate optional APIs with
  `.Capabilities.APIVersions.Has` and check `.Capabilities.KubeVersion`;
  tests pass `--api-versions` / `--kube-version`.
- **Big releases.** The release record is stored in a Secret (1 MiB limit).
  Don't embed large files; mount them from a ConfigMap built elsewhere, or
  fetch them at runtime.

## Config rollout

Add a checksum annotation so pods restart when their config changes:

```yaml
annotations:
  checksum/config: {{ include (print $.Template.BasePath "/configmap.yaml") . | sha256sum }}
```

## Hooks and tests

- Hooks (`helm.sh/hook`) are not part of the release: they are not rolled
  back or deleted with it. Set
  `helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded`, make the
  job idempotent, and set `ttlSecondsAfterFinished`. Prefer an init
  container or the app's own migration on start when that is safe.
- `templates/tests/` holds `helm test` pods that check something real
  (the service answers on its port). Use a small Chainguard image
  (`cgr.dev/chainguard/curl`).

## NOTES.txt

Tell the user what to do next: how to reach the service, which values to
check, and where the README is. Keep it short. Render warnings for deprecated
values here (`{{- if .Values.oldKey }}WARNING: oldKey is deprecated, use newKey{{ end }}`).

_Created using Anthropic Claude._
