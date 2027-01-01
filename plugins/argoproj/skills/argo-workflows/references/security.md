# Security

Upstream: `docs/security.md`, `docs/workflow-rbac.md`, `docs/service-accounts.md`, `docs/service-account-secrets.md`,
`docs/argo-server-sso.md`, `docs/argo-server-auth-mode.md`, `docs/workflow-restrictions.md`, `docs/workflow-pod-security-context.md`.

Rule of thumb: **permission to create a Workflow in a namespace is permission to run any pod there, as any ServiceAccount there.**
Guard create rights, keep privileged ServiceAccounts out of user namespaces, and enforce admission policy and Pod Security Standards.

## Workflow ServiceAccount

Never use `default`. Minimum for the executor:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: workflow-executor
rules:
  - apiGroups: [argoproj.io]
    resources: [workflowtaskresults]
    verbs: [create, patch]
```

Bind it to a per-workload ServiceAccount. Add only what `resource` templates or your code need.
`automountServiceAccountToken: false` keeps the token out of main; give the executor a separate token with `executor.serviceAccountName`.
`http` / `plugin` agent rights: see [troubleshooting.md](troubleshooting.md).

## Pod hardening

Pods run as root unless told otherwise. Set in `workflowDefaults`:

```yaml
spec:
  securityContext:
    runAsNonRoot: true
    runAsUser: 8737
    seccompProfile: {type: RuntimeDefault}
```

and the executor image `quay.io/argoproj/argoexec:<version>-nonroot`. Set container-level
`allowPrivilegeEscalation: false` and `capabilities.drop: [ALL]` via `mainContainer` / `executor` config.
`podSpecPatch` can rewrite any pod field, including security context: treat parameters that reach it as privileged input.

## Restricting submissions

```yaml
data:
  workflowRestrictions: |
    templateReferencing: Secure   # or Strict
```

`Strict`: only `workflowTemplateRef` workflows, with submitters limited to an allow-list of fields
(`arguments`, `entrypoint`, `priority`, TTL, GC and a few others). `Secure`: also errors the run if the template changes.
`WORKFLOW_USER_OVERRIDE_ALLOWLIST` widens the list; think hard before adding `podSpecPatch`, `volumes` or `serviceAccountName`.
Upcoming v4.1.9 / v4.0.18 additionally reject a submitter's own `configMapKeyRef` parameters.
Parameters can still inject into shell scripts written by template authors.

## Argo Server

Auth modes (`--auth-mode`, repeatable):

| Mode | Identity used |
|---|---|
| `client` (default) | caller's Kubernetes bearer token |
| `sso` | ServiceAccount selected by RBAC rule, else the server's own |
| `server` | server ServiceAccount for **everyone**: do not expose it |

Keep TLS on, rate limit (`--api-rate-limit`, default 1000 per IP per second), log client IPs at the load balancer, and restrict ingress.
Artifacts served in the UI are attacker-controllable content; keep the default content security policy.

## SSO

```yaml
  sso: |
    issuer: https://idp.example.com
    clientId: {name: argo-sso, key: client-id}
    clientSecret: {name: argo-sso, key: client-secret}
    redirectUrl: https://argo.example.com/oauth2/callback
    scopes: [groups, email]
    sessionExpiry: 10h
    rbac: {enabled: true}
```

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: team-a-operators
  annotations:
    workflows.argoproj.io/rbac-rule: "'team-a-operators' in groups"
    workflows.argoproj.io/rbac-rule-precedence: "10"
```

- Without `rbac.enabled`, every SSO user acts as the server ServiceAccount.
- Higher precedence wins; equal precedence is arbitrary. No match means denied. A catch-all rule `"true"` should be read-only.
- Each mapped ServiceAccount needs a `kubernetes.io/service-account-token` Secret, named `<sa>.service-account-token`
  or referenced by the annotation `workflows.argoproj.io/service-account-token.name`.
- `SSO_DELEGATE_RBAC_TO_NAMESPACE=true` lets namespace owners define rules.
- Claims are fixed until the session expires (default 10h). Revoking all sessions: delete the `sso` Secret and restart every
  server replica (**destructive**: logs everyone out).
- Large group lists: `filterGroupsRegex`. Claim name: `customGroupClaimName`. Never use `insecureSkipVerify` in production.

## Secrets and supply chain

- Reference secrets by `secretKeyRef` or mounts, never as workflow parameters (stored in etcd, archive and UI).
- Executor logs and archived logs can hold secrets your steps print. Before 4.2, resource templates with `jqFilter`
  outputs logged the whole resource at info level.
- Pin images by digest, restrict registries, treat artifact and executor plugins as trusted code.
- NetworkPolicy: server ingress from the gateway; controller metrics from monitoring; egress to API server, database, object store.
- Vulnerability reports follow the repo's `SECURITY.md`.
