# Upgrades and releases

## Versioning (chart SemVer)

| Change | Bump |
|---|---|
| Docs, comments, CI only, but the packaged chart changed | patch |
| Bug fix with an unchanged values contract and unchanged default render (or a render that is only corrected) | patch |
| New optional value or resource, defaulting off; new appVersion with no chart behaviour change | minor |
| Changed default behaviour that users will notice | minor, with a changelog line saying so (major if it can break running workloads) |
| Removed or renamed value, renamed resource, changed selector or fullname, new required value, raised `kubeVersion` | major, plus `UPGRADING.md` |

`appVersion` follows the packaged software. Bumping it alone is a chart
minor (or patch, if your repo says so in `MAINTAINING.md`); pick one rule
per repo and write it down.

## What breaks real upgrades

- **Immutable fields:** Deployment/StatefulSet `spec.selector`, StatefulSet
  `volumeClaimTemplates` and `serviceName`, Service `clusterIP`, Job
  `spec.template`, PVC `storageClassName` and size decreases. Changing them
  fails `helm upgrade`.
- **Renames:** changing a resource's name (or the `fullname` helper) deletes
  the old object and creates a new one, which means downtime and lost PVC
  bindings. Treat helper output as API.
- **Ownership:** adopting resources created outside Helm needs the
  `meta.helm.sh/release-name`/`-namespace` annotations, or Helm 4's
  `--take-ownership`. Document it.
- **CRDs** from `crds/` never upgrade (see `chart-design.md`).
- **Hooks and PVC contents** are not rolled back.

## Deprecating a value (the routine users can follow)

1. Add the new key. Keep honouring the old one, with the new key winning:
   `{{ .Values.newKey | default .Values.oldKey }}` (mind the `default`
   trap for booleans).
2. Mark the old key in `values.yaml`: `# -- DEPRECATED (since 1.5.0, removed
   in 2.0.0): use newKey`.
3. Print a warning in `NOTES.txt` when the old key is set.
4. Add a test for both keys. Add a changelog entry.
5. In the next major, remove the old key, add a `fail` naming the
   replacement when it is set (for one major), and add the step to
   `UPGRADING.md`.

## UPGRADING.md entry shape

```markdown
## 1.x to 2.0.0

- `service.port` is now `service.ports.http`. Move the value; the chart fails with a message if the old key is set.
- Selector labels changed, so the Deployment must be recreated:
  `kubectl delete deployment <release>-web --cascade=orphan` before upgrading (pods keep running), then `helm upgrade`.
- Verify: `helm template` with your values shows no `service.port`; after the upgrade, `kubectl rollout status deploy/<release>-web`.
```

Each entry says what changed, what to do, and how to verify.

## Helm 4 (verified against v4.3.3)

- `--rollback-on-failure` replaces `--atomic`, and `--force-replace`
  replaces `--force`. Old flags in scripts and CI fail; update them in the
  same change that moves to Helm 4.
- `--server-side` (`true`/`false`/`auto`) uses server-side apply; with
  `--force-conflicts` it takes over conflicting fields.
- `--wait` takes a strategy (`--wait` alone means `watcher`), and
  `--wait-for-jobs` waits for Jobs.
- `--dry-run` takes `none`, `client` or `server`. Use `server` for admission
  and immutable-field checks, and `--hide-secret` to keep Secrets out of
  dry-run output.
- `--take-ownership` adopts existing resources.
- Charts stay `apiVersion: v2`. Check `helm <cmd> --help` for anything else
  rather than relying on memory.

## Publishing

- Prefer an OCI registry: `helm package charts/x` then
  `helm push x-1.4.0.tgz oci://<registry>/charts`. Or use
  `chart-releaser` for GitHub Pages repos. Publish from CI on merge, never
  from a laptop.
- Sign with cosign (OCI) or provenance files (`helm package --sign`), and
  attach the chart's SBOM or image digests where the platform asks.
- A published version is immutable. Fix forward with a new version, never
  re-push the same version.
- Don't publish or push without explicit approval.

## Rollout

- Promote the same chart version through environments (dev, staging, one
  region or canary cluster, then the fleet). Values files per environment
  live with the deployment, not in the chart.
- Review `helm diff upgrade` (plugin) or the GitOps diff before every
  production change. State the blast radius and the rollback command
  (`helm rollback <release> <revision>`, or reverting the GitOps commit).

_Created using Anthropic Claude._
