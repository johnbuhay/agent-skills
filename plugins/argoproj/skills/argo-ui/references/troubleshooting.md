# Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `only-allow` error on install | npm or yarn used in argo-ui | Use pnpm |
| Invalid hook call / two Reacts after linking | Linked checkout resolves its own React | Use yalc, or alias `react` to the consumer copy |
| Peer dependency errors after a pin bump | React 17/18 consumer, argo-ui needs 19 | Pin an older SHA or upgrade React |
| Jest syntax error inside `node_modules/argo-ui` | Source package not transformed | Add `argo-ui` to the `transformIgnorePatterns` exception |
| SCSS or font not found | Deep path moved, or assets not copied | Check webpack copy of `argo-ui/src/assets` |
| `Module not found: argo-ui/src/...` after bump | File moved or removed | `git log --stat <old>..<new> -- src/` |
| Extension tab absent | File name not `extension*.js`, symlinked, wrong directory, or group/kind glob mismatch | Check files in pod and `/extensions.js`; use `**` for core group |
| Console: `Extension ... failed to load` | Script threw at registration | Fix error; check externals |
| Extension crashes with hook or element errors | Bundled React or JSX runtime | Externalise `react`, `react-dom`, `react/jsx-runtime` |
| Installer init container fails | URL, checksum or egress | `kubectl -n argocd logs <server-pod> -c <extension name>` |
| Proxy returns 401/403 | Missing cookie or headers, or RBAC | Add headers; grant `applications, get` and `extensions, invoke` |
| Proxy returns 404 | Flag off or config invalid (duplicate names) | Check `argocd-cmd-params-cm`, server logs |
| `SlidingPanel` or `DataLoader` behaves differently after bump | Recent fixes changed behaviour | Read the commits in the range |
