---
name: argo-ui
description: "Shared React component library argoproj/argo-ui and Argo CD UI extensions. Use when changing argo-ui components or styles, linking a local argo-ui into the argo-cd, argo-rollouts or argo-workflows UI, running Storybook or tests, bumping the argo-ui commit pin in a consumer, or writing, packaging, deploying or debugging an Argo CD UI extension or proxy extension."
metadata:
  short_description: Build shared React components and extensions for the Argo CD interface.
  category: Engineering
---

# argo-ui

Checked 2026-12-29: argo-ui master 5ba1b33 (2026-12-15); consumers at releases argo-cd v3.6.7, argo-rollouts v1.11.0, argo-workflows v4.1.8, and argo-cd master afca940b9 for extension docs and code. argo-ui has no current release line.

## Mental model

- A source-only library: `main` and `types` point at `src/index.ts`. The consumer's bundler compiles TypeScript and SCSS.
- Consumers depend on a git commit SHA, not a registry version. A merged fix ships only after the consumer bumps its pin and releases.
- Two generations: `src/` (`argo-ui`) and hooks-based `v2/` (`argo-ui/v2`).
- It is a development library. There is nothing to operate in a cluster.
- Argo CD extensions are a separate mechanism: plain JavaScript loaded by argocd-server. They need not use argo-ui.

## Decision rules

| Goal | Route |
|---|---|
| Change shared look or behaviour | PR to argo-ui, then pin bump PR in the consumer |
| Change one product's screen | PR to that repo's `ui/` |
| Add org-specific UI to Argo CD | UI extension, no fork |
| Extension needs a backend API | UI extension plus proxy extension |
| Bump argo-ui in Rollouts or Workflows | Check React peer range first: argo-ui needs React 19, they are on 17 and 18 |

## Safe triage (read-only first)

```bash
grep '"argo-ui"' ui/package.json                        # pinned SHA in a consumer
git -C argo-ui log --oneline <pinned-sha>..origin/master  # what a bump brings
curl -s https://<argocd-host>/extensions.js | grep '^// source:'   # loaded extensions
kubectl -n argocd exec deploy/argocd-server -- ls -R /tmp/extensions
kubectl -n argocd get cm argocd-cm -o jsonpath='{.data.extension\.config}'
```

`/extensions.js` may need authentication or a different path depending on your ingress and root path.

## Best practices

- Never bundle React in an extension; use the globals Argo CD provides.
- Pin extension downloads by version and checksum.
- Develop against a linked checkout, but never commit the linked path into a consumer lockfile.
- Add a story and a test with a component change.
- Treat an argo-ui change as affecting three products; deep imports (`argo-ui/src/...`) make file moves breaking.

## References

| File | Contents |
|---|---|
| [consumers.md](references/consumers.md) | Contents, how each project consumes it, pin bumps |
| [development.md](references/development.md) | Setup, linking, Storybook, tests, contributing |
| [extensions.md](references/extensions.md) | Argo CD UI and proxy extensions, security |
| [troubleshooting.md](references/troubleshooting.md) | Build, link and extension failures |
| [project-state.md](references/project-state.md) | Activity, releases, compatibility |
