# example

![Version: 0.2.0](https://img.shields.io/badge/Version-0.2.0-informational?style=flat-square) ![Type: application](https://img.shields.io/badge/Type-application-informational?style=flat-square) ![AppVersion: 1.0.0](https://img.shields.io/badge/AppVersion-1.0.0-informational?style=flat-square)

Stateless HTTP service. Copy this skeleton, rename it, and delete what you do not need.

## What it deploys

A Deployment and Service, plus an optional ServiceAccount, PodDisruptionBudget
and Ingress. Pods run with the restricted Pod Security profile by default.

## Quick start

```bash
helm install my-example ./charts/example \
  --set image.repository=cgr.dev/chainguard/nginx --set image.digest=sha256:<digest>
```

`image.repository` is the only required value.

## Maintaining

Routine changes (add a value, add a resource, bump, deprecate, release) are
in [MAINTAINING.md](MAINTAINING.md). Breaking changes between major versions
are in [UPGRADING.md](UPGRADING.md).

## Requirements

Kubernetes: `>=1.29.0-0`

## Values

### Escape hatches

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| affinity | object | `{}` | Affinity (passed through verbatim). |
| nodeSelector | object | `{}` | Node selector (passed through verbatim). |
| podAnnotations | object | `{}` | Extra pod annotations (passed through verbatim). |
| podLabels | object | `{}` | Extra pod labels (passed through verbatim; never used in selectors). |
| tolerations | list | `[]` | Tolerations (passed through verbatim). |

### Workload

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| containerPort | int | `8080` | Port the container listens on. |
| env | object | `{}` | Environment variables as a map (`NAME: value`); maps merge across values files. |
| probes.liveness | object | `{"failureThreshold":3,"httpGet":{"path":"/","port":"http"},"periodSeconds":20}` | Liveness probe: is the process stuck? Must not depend on downstreams. |
| probes.readiness | object | `{"httpGet":{"path":"/","port":"http"},"periodSeconds":10}` | Readiness probe: can the pod serve traffic? |
| replicaCount | int | `2` | Number of pods. Ignored when `autoscaling` is managed elsewhere. |
| resources | object | `{"limits":{"memory":"128Mi"},"requests":{"cpu":"50m","memory":"64Mi"}}` | CPU and memory requests and limits. Tune these; no CPU limit by default. |
| terminationGracePeriodSeconds | int | `30` | Seconds Kubernetes waits after SIGTERM. Keep above preStop sleep plus drain time. |

### Naming

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| fullnameOverride | string | `""` | Override the full resource name. |
| nameOverride | string | `""` | Override the chart name used in resource names. |

### Image

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| image.digest | string | `""` | Image digest (`sha256:...`). When set it wins over `tag`. |
| image.pullPolicy | string | `"IfNotPresent"` | Kubernetes image pull policy. |
| image.repository | string | `""` | Image repository. Required: the chart fails with a message if empty. Prefer cgr.dev/chainguard/<name> when an equivalent exists. |
| image.tag | string | `""` | Image tag. Empty means `.Chart.AppVersion`. Never `latest` in production. |
| imagePullSecrets | list | `[]` | Names of existing Secrets used to pull the image. |

### Networking

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| ingress.annotations | object | `{}` | Extra Ingress annotations. |
| ingress.className | string | `""` | IngressClass name. |
| ingress.enabled | bool | `false` | Create an Ingress. |
| ingress.host | string | `""` | Host name. Required when `ingress.enabled` is true. |
| service.port | int | `80` | Service port; traffic goes to the container's `http` port. |
| service.type | string | `"ClusterIP"` | Service type. |

### Availability

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| podDisruptionBudget.enabled | bool | `true` | Create a PodDisruptionBudget. Recommended whenever `replicaCount` > 1. |
| podDisruptionBudget.maxUnavailable | int | `1` | Pods that may be unavailable during voluntary disruptions. |
| topologySpread | bool | zone and hostname spread, ScheduleAnyway | Spread pods across zones and nodes; ScheduleAnyway keeps small clusters schedulable. |

### Security

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| podSecurityContext | object | `{"runAsNonRoot":true,"seccompProfile":{"type":"RuntimeDefault"}}` | Pod security context (Pod Security Standards: restricted). |
| securityContext | object | `{"allowPrivilegeEscalation":false,"capabilities":{"drop":["ALL"]},"readOnlyRootFilesystem":true}` | Container security context (Pod Security Standards: restricted). |
| serviceAccount.automountToken | bool | `false` | Mount the API token. Leave false unless the app calls the Kubernetes API. |
| serviceAccount.create | bool | `true` | Create a ServiceAccount for the pods. |
| serviceAccount.name | string | `""` | Name of the ServiceAccount to use. Empty means the chart's full name. |

_This README is generated by helm-docs from `values.yaml` and `README.md.gotmpl`. Do not edit it by hand._
