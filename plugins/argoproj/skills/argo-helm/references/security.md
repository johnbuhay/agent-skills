# Security

## IRSA and Pod Identity

Argo CD managing EKS clusters: the trust policy needs the controller, applicationset controller and server ServiceAccounts.

```yaml
controller:
  serviceAccount:
    annotations: {eks.amazonaws.com/role-arn: arn:aws:iam::<account-id>:role/<role>}
applicationSet:
  serviceAccount:
    annotations: {eks.amazonaws.com/role-arn: arn:aws:iam::<account-id>:role/<role>}
server:
  serviceAccount:
    annotations: {eks.amazonaws.com/role-arn: arn:aws:iam::<account-id>:role/<role>}
```

Cluster Secrets and trust policy: argo-cd `docs/operator-manual/declarative-setup.md`. For ECR OCI or SOPS access, annotate `repoServer.serviceAccount`.

argo-workflows S3 without static keys:

```yaml
useStaticCredentials: false
artifactRepository:
  s3:
    bucket: <bucket>
    endpoint: s3.amazonaws.com
    region: <region>
    useSDKCreds: true
controller:
  serviceAccount:
    annotations: {eks.amazonaws.com/role-arn: arn:aws:iam::<account-id>:role/<role>}
workflow:
  serviceAccount:
    create: true
    annotations: {eks.amazonaws.com/role-arn: arn:aws:iam::<account-id>:role/<role>}
```

Pod Identity needs no annotation; create the association for the same namespace and ServiceAccount names.

## Auth defaults to check

| Component | Default | Action |
|---|---|---|
| argo-cd | local `admin` enabled (`configs.cm."admin.enabled"`) | Configure SSO, then disable admin |
| argo-cd RBAC | `configs.rbac."policy.default"` empty | Keep it empty or read-only; grant by group |
| argo-cd exec | `configs.cm."exec.enabled": false` | Leave off unless needed |
| argo-workflows server | `server.authModes: []`, so the binary default `client` applies | Use `sso` and/or `client`. `server` mode gives every caller the server's permissions. (The chart README states the default is `server`; the chart and v4.1.8 source do not.) |
| argo-rollouts dashboard | No authentication; `dashboard.readonly: false` | Set `readonly: true`; expose only behind an authenticating proxy, or not at all |
| image-updater webhook | TLS on | Do not disable without a mesh or proxy in front |

## Secrets

- `helm get values` / `get manifest` and release Secrets reveal anything passed in values. Keep repo credentials, SSO client secrets and webhook secrets in externally managed Secrets (`configs.secret.createSecret: false` if you own `argocd-secret` completely).
- argo-cd 10.20.0 stopped mounting ServiceAccount tokens in repo-server and Redis. Do not re-enable unless a plugin needs the Kubernetes API.

## Network

`global.networkPolicy.create: true` (argo-cd). `global.networkPolicy.defaultDenyIngress` is false by default. In a mesh, add AuthorizationPolicy and PeerAuthentication yourself.

## Supply chain

```bash
# fingerprint 2B8F22F57260EFA67BE1C5824B11F800CD9D2252
curl -fsSLO https://argoproj.github.io/argo-helm/pgp_keys.asc   # downloads a file
gpg --dearmor < pgp_keys.asc > pubring.asc
helm pull --verify oci://ghcr.io/argoproj/argo-helm/argo-cd --version 10.20.14 --keyring pubring.asc
```

Images come from upstream projects and third parties (Redis, HAProxy, Dex, exporters). Mirror and pin them as your policy requires.
