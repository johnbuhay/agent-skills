# Maintainer playbook

Recipes for routine chart changes, written so that a maintainer who did not
author the chart can follow them. Put a trimmed copy in each chart's
`MAINTAINING.md` (template: `assets/chart-skeleton/MAINTAINING.md`) and
adjust the commands to the repo.

Every recipe ends with **update the map** and **verify**:

- **Update the map:** `# --` comments, schema, `helm-docs`, changelog,
  `UPGRADING.md` if anything broke.
- **Verify:** `helm template` with zero values, `helm lint --strict` with
  each `ci/` file, unit tests,
  golden diff, `ct lint`.

## Add a value

1. Decide whether users really need to change this field. If only one team
   needs it once, an escape hatch (`extraEnv`, `podAnnotations`) may be
   enough.
2. Add the key to `values.yaml` in the right `# @section`, with a safe
   default that keeps the current render unchanged, and a `# --` comment
   saying what it does and when to change it.
3. Add it to `values.schema.json` (type, enum or limits).
4. Write the test first (set the value, assert the field), then the
   template change.
5. Bump the chart minor and add a changelog line. Update the map, then
   verify.

## Add a resource

1. Add a toggle `<thing>.enabled: false` with its settings nested beside it.
2. Add one new file `templates/<kind>.yaml`, guarded on the first line.
   Reuse the name and label helpers.
3. Write tests for enabled (fields right), disabled (absent) and invalid
   input (clear `fail`).
4. Add a `ci/<thing>-values.yaml` that enables it, so `ct` and the golden
   renders cover it.
5. Bump the chart minor. Update the map, then verify.

## Bump the application version

1. Set `appVersion` (quoted). If the image tag is pinned in values, update
   it or leave it empty to follow `appVersion`.
2. Read the application's release notes for new env vars, ports or probes,
   and decide whether any chart change is needed.
3. Bump the chart version per the repo rule. Regenerate golden files and the
   README, then verify.

## Bump a dependency

1. Change the version in `Chart.yaml`, then run `helm dependency update` and
   commit `Chart.lock`.
2. Read the subchart's changelog and upgrade notes, and diff the render with
   your values before and after.
3. Bump the chart (major if the subchart's change breaks your users). Update
   the map, then verify.

## Rename or remove a value

Never do this in place. Follow the deprecation routine in
`upgrades-and-releases.md`: add the new key, keep honouring the old one,
warn in `NOTES.txt`, and remove it in the next major with an `UPGRADING.md`
entry.

## Fix a rendering bug

1. Reproduce: add a fixture that triggers it and a failing assertion.
2. Fix the template. Check that the golden diff shows only the intended
   change.
3. Bump the chart patch, add a changelog line, then verify.

## Refactor templates

1. Make sure golden renders exist for every `ci/` file (create them first if
   needed, in their own commit).
2. Refactor in small steps. The golden diff must stay empty after each one.
3. No version bump is needed if the packaged output is byte-identical and
   the repo allows it; otherwise bump the patch.

## Release

1. Merge to the default branch with the version bumped.
2. CI packages, signs and pushes the chart (or chart-releaser publishes it).
3. Check that the new version is listed (`helm show chart oci://.../x --version <v>`).
4. Roll out per environment (`upgrades-and-releases.md`).

## Adopt an inherited chart

When you take over a chart nobody understands:

1. **Survey.** Render the defaults and each known values file; list the
   resources, names and labels. This is the current contract. Save the
   renders as golden files before touching anything.
2. **Draw the map.** Add `# --` comments to every value (`helm-docs`
   lists the undocumented ones), group them in sections, and write
   `MAINTAINING.md`. No behaviour change yet.
3. **Add a safety net:** a zero-values lint, golden renders, and a handful of
   unit tests on selectors, names and security defaults.
4. **Clean up in small PRs.** Remove dead templates, collapse duplicated
   blocks into helpers, and add the schema, with the golden diff empty on
   each.
5. **Fix behaviour last.** Each fix gets a test and a version bump. Breaking
   fixes are batched into one major with `UPGRADING.md`.

_Created using Anthropic Claude._
