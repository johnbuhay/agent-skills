# Contributing to argo-helm

Read `CONTRIBUTING.md`, `AGENTS.md` and `ARCHITECTURE.md` in the repo; they are authoritative and change.

## Layout

`charts/<chart>/` (`Chart.yaml`, `values.yaml`, `templates/`, `ci/*.yaml`, `changes/`, `README.md.gotmpl`), `scripts/`, `.github/configs/` (ct, kind, dependency digests), `.github/workflows/`.

## Rules

- One chart per PR. Draft PR first. Conventional Commit title with the chart as scope: `fix(argo-cd): ...`.
- DCO sign-off on every commit (`git commit -s`).
- Keep the PR template and tick only what you verified. AI-assisted PRs add the checklist line from `AGENTS.md`, left unticked for the verifier.
- Exactly one change fragment per changed chart, even for docs-only changes. New charts add none.
- Do not edit `version` or `artifacthub.io/changes`; the publish workflow writes them after merge.
- New values need backwards-compatible defaults. Behaviour behind a value needs a `ci/` values file.
- Never hand-edit a chart `README.md`.

```yaml
# charts/argo-cd/changes/extension-volume-mounts.yaml
bump: minor              # major | minor | patch
kind: added              # added | changed | deprecated | removed | fixed | security
description: Support custom volumeMounts on extensionList entries   # quote if it has ": " or " #"
```

Bump: major for rewrites or destructive/incompatible changes; minor for new chart functionality, app major updates or small incompatibilities; patch for app patches and compatible options. A major also needs a `### NEXT` heading under Upgrading in `README.md.gotmpl`.

## Commands

```bash
helm repo add dandydeveloper https://dandydeveloper.github.io/charts/
helm dependency build charts/argo-cd
helm template r charts/<chart> > before.yaml     # on main, then again on your branch and diff
./scripts/helm-docs.sh             # helm-docs 1.9.1 via Docker, or downloaded binary
./scripts/lint.sh                  # chart-testing v3.14.0 in Docker
./scripts/lint-changelog.sh        # needs yq; compares against origin/main
```

Commit before `lint-changelog.sh`; it reads `origin/main...HEAD`.

## Version bumps

- App bump: update image tags in `values.yaml` and `appVersion`, add a fragment, and refresh CRDs with `scripts/update-<chart>-crds.sh <tag>` (mutates the working tree).
- Dependency bump (`redis-ha`): update `.github/configs/chart-dependencies.sha256`; `scripts/verify-chart-dependencies.sh` enforces it.

## CI and release

PR checks: Artifact Hub lint, `ct lint`, fragment check, no symlinks, helm-docs clean, `ct install` on kind for each `ci/` values file, PR title. Merge to `main` runs `publish.yml`: fold fragments into the version, then package, sign, publish to the Helm repo, GHCR and GitHub releases. Two approvals, one from a code owner.
