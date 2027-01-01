# Security

Upstream: `docs/operator-manual/rbac.md`, `security.md`, `user-management/`,
`secret-management.md`, `app-sync-using-impersonation.md`, `tls.md`, `mtls.md`.

## Threat model in one line

The controller usually holds cluster-admin everywhere it deploys, so write access
to Argo CD config, the `argocd` namespace, an admin project's source repo or
ApplicationSet generator data is cluster-admin.

## RBAC

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: argocd-rbac-cm
  namespace: argocd
  labels: {app.kubernetes.io/part-of: argocd}
data:
  policy.default: role:none        # no matching policy lines, so no access
  scopes: '[groups]'
  policy.csv: |
    p, role:team-a, applications, get,  team-a/*, allow
    p, role:team-a, applications, sync, team-a/*, allow
    p, role:team-a, logs,         get,  team-a/*, allow
    g, <sso-group>, role:team-a
```

- Format `p, subject, resource, action, object, effect`. `deny` wins.
- `policy.default` applies to every authenticated user and cannot be denied.
- Objects: apps `<project>/<app>` (or `<project>/<ns>/<app>`); clusters are the
  server URL (optionally `<project>/<url>`), not the name.
- Globs do not treat `/` as a separator. For resource-level rules write all
  parts: `delete/*/Pod/*/*`.
- `update`/`delete` on an app do not include its resources since 3.0.
- Dangerous: `exec, create` (shell in pods; also needs `exec.enabled`),
  `override` (sync arbitrary manifests), `applications, update` or
  `applicationsets, create`, `projects, update`, `repositories` and `clusters`
  writes.
- Harden: `application.sync.requireOverridePrivilegeForRevisionSync: "true"`;
  `server.rbac.rollback.enforce.enable: "true"` to separate `rollback` from
  `sync`.

Validate before applying:

```bash
argocd admin settings rbac validate --policy-file policy.csv
argocd admin settings rbac can role:team-a sync applications 'team-b/x' --policy-file policy.csv
```

## Accounts and SSO

- Configure SSO (`oidc.config`, or `dex.config` for non-OIDC providers) and
  `url`, then set `admin.enabled: "false"`.
- Delete the initial-password Secret (`argocd-initial-admin-secret`) once used.
- Local accounts (`accounts.<name>: apiKey`) only for automation; prefer
  project role tokens with an expiry
  (`argocd proj role create-token <project> <role> -e 24h`). Tokens have no
  expiry by default and are shown once; revoke with `delete-token`.
- Keep anonymous access off (`users.anonymous.enabled`).

## Tenancy

- One project per tenant; restrict `sourceRepos`, `destinations`,
  `clusterResourceWhitelist`; deny `argocd` and `kube-system` as destinations.
- `permitOnlyProjectScopedClusters` for hard cluster ownership.
- Impersonation (beta since 3.5): `application.sync.impersonation.enabled` plus
  `spec.destinationServiceAccounts` makes sync (3.5+: all server operations) use
  a tenant ServiceAccount. Keep `enforced` true.

```yaml
destinationServiceAccounts:
  - server: https://kubernetes.default.svc
    namespace: team-a-*
    defaultServiceAccount: team-a-deployer
```

- Verify sources with `spec.sourceIntegrity` (3.5+, replaces `signatureKeys`).

## Secrets

Prefer secrets created on the destination cluster (External Secrets Operator,
Secrets Store CSI, Sealed Secrets). Generation-time injection (for example a
Vault plugin) leaves plaintext in Redis and readable through the repo-server;
upstream strongly advises against it.

If an ExternalSecret-style operator writes into objects Argo CD tracks, keep the
generated Secret out of Git. Argo CD masks Secret data in the UI and diff, not
in your repo or plugin logs.

## Repository credentials

Short-lived app credentials (for example a GitHub App) over personal tokens;
`repo-creds` templates matched by URL prefix (keep prefixes narrow); `project`
field to scope; separate read and write Secrets for the hydrator.

## Network and transport

- Keep the shipped NetworkPolicies, and verify your CNI enforces them: Redis and
  repo-server must not be reachable by tenants.
- repo-server mTLS (3.5+): create Secret `argocd-repo-server-mtls`
  (`client-ca.crt`, `client.crt`, `client.key`); see `mtls.md`.
- Terminate TLS properly on argocd-server; avoid `--insecure` to remote clusters.
- Set webhook secrets (3.7 rejects events for providers without one).
- Restrict the server with trusted proxies and source IP logging if exposed.

## Patch

Argo CD supports the three latest minors and ships security fixes often. Track
GitHub security advisories and the release page. Release assets are signed:
`docs/operator-manual/signed-release-assets.md`.

## Audit

Kubernetes events on Applications record operations and resource actions; API
server logs carry the user. Ship both, plus `argocd_login_request_total`.
