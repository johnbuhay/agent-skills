# Maintaining this chart

Everything you need to change this chart without its original author. If a
routine change is not covered here, add it after you have done it once.

## Rules of the road

- Bump `version` in `Chart.yaml` on every change: patch for fixes, minor
  for new optional values or resources and for `appVersion` bumps, major for
  anything that breaks existing values or resources (then also write
  `UPGRADING.md`).
- Never rename resources, change selector labels or the `example.fullname`
  helper, or remove a value in a minor release.
- Every value has a `# --` comment and a `# @section`, and is listed in
  `values.schema.json`.
- Never edit `README.md` by hand: run `helm-docs`.
- Changes are recorded in `Chart.yaml` under `artifacthub.io/changes`, or in
  `CHANGELOG.md`; this repo uses: **<choose one and write it here>**.

## Check your change

Run from the repository root (replace `charts/example`):

```bash
helm template t charts/example                         # must fail only on image.repository
helm lint --strict charts/example -f charts/example/ci/default-values.yaml
helm template t charts/example -f charts/example/ci/default-values.yaml
helm-docs --chart-search-root charts
ct lint --charts charts/example --target-branch main
```

Add the repo's unit tests and golden-render diff here once they exist.

## Add a value

1. Add the key to `values.yaml` under the right `# @section`, with a default
   that keeps today's render unchanged and a `# --` comment.
2. Add it to `values.schema.json`.
3. Add or extend a test (or a `ci/*-values.yaml`) that sets the value.
4. Use it in the template. Bump the minor version, run `helm-docs`, then
   check your change.

## Add a resource

1. Add `<thing>.enabled: false` and its settings to `values.yaml` and the
   schema.
2. Create `templates/<kind>.yaml` starting with
   `{{- if .Values.<thing>.enabled }}`, using the name and label helpers.
3. Add `ci/<thing>-values.yaml` that enables it.
4. Bump the minor version, run `helm-docs`, then check your change.

## Deprecate or rename a value

1. Add the new key, and keep reading the old one as a fallback.
2. Mark the old key `DEPRECATED (since x.y.z, removed in N.0.0)` in its
   comment, and add a warning to `templates/NOTES.txt`.
3. In the next major, remove it, `fail` with the new name if it is still
   set, and add the step to `UPGRADING.md`.

## Bump the application

Set `appVersion` (quoted), read the app's release notes for new ports, env
vars or probes, bump the chart version, run `helm-docs`, then check your
change.

## Release

Merge with the version bumped. CI packages and publishes the chart. Never
re-publish an existing version; fix forward with a new one.
