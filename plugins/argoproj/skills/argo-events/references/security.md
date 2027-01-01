# Security

## Threat model

Anyone who can reach a source (webhook, topic, queue) supplies the data that Sensors turn into cluster actions. Anyone who can create Sensors can act with any ServiceAccount in that namespace.

## RBAC

- Controller ClusterRole `argo-events-role` manages pods, services, configmaps, PVCs, deployments, statefulsets, leases and **secrets** (create, get, list, update, patch, delete) cluster-wide in the cluster install. Prefer namespaced install, or scope the Secret rule per namespace as the manifest comment suggests.
- Aggregated ClusterRoles give built-in `admin` and `edit` full control of the three CRDs. Review who holds `edit`.
- EventSource pods need a ServiceAccount only for `resource` (list, watch), calendar persistence (configmaps), k8s leader election (leases), or cloud identity.
- Sensor pods need one for `k8s` and `argoWorkflow` triggers.

| Operation | Verbs on the target |
|---|---|
| `k8s` create | `create` (with `update`/`patch`/`delete`: add `get` and that verb) |
| argo `submit` | `create`, `list` on workflows (plus `get` for `policy` checks) |
| argo `submit-from` | the above plus `get` on the source template |
| argo `resume`/`retry`/`stop`/`suspend`/`terminate`/`resubmit` | `get`, `update`/`patch`, `create` for resubmit |

`examples/rbac/sensor-rbac.yaml` grants `*` on workflow resources; narrow it before use.

## Webhook authentication

| Mechanism | Fields |
|---|---|
| Bearer token | `authSecret` |
| HTTP Basic (**master-only**) | `basicAuth.username`, `basicAuth.password`; not with `authSecret` |
| Provider signatures | `github.webhookSecret`, `gitlab.secretToken`, `slack.signingSecret`, `bitbucketserver.webhookSecret`, `sns.validateSignature` |
| TLS on the pod | `serverCertSecret`, `serverKeySecret` |

A webhook with none of these accepts anything. The event carries request headers into the bus (`Authorization` is masked, other secret headers are not), so data filters can check headers and `debug` logs expose them.

## SNS specifics

- Set `validateSignature: true` (default false). The code verifies with SHA1, so keep the topic on SignatureVersion 1.

## Injection

- Prefer passing event values as Workflow parameters consumed through env vars; never interpolate them into shell script bodies (`{{...}}` in a `script` is injectable).
- `useRawData: true` lets a payload insert objects and arrays. Do not target `spec`, `metadata.namespace`, `serviceAccountName`, `image`, `command` or URLs with attacker-controlled data.
- `dataTemplate` and filter templates use sprig; authors of Sensors can read the Sensor pod environment through it.
- Pin `source.git` to a commit or tag and `source.url` to a host you control.

## Secrets and transport

- Reference Secrets by `secretKeyRef`-style selectors; they are mounted as files. Never put tokens in `headers`, `metadata` or inline resources (use `secureHeaders`).
- JetStream native uses TLS and password auth by default and encrypts the store. On NATS 2.10+ with v1.9.12+ it uses the generated key; 2.8/2.9 keep a literal placeholder key, so treat those stores as unencrypted and move up.
- Kafka: set `tls` and `sasl`. STAN `auth: none` is unauthenticated.
- Restrict the bus with NetworkPolicy to EventSource, Sensor and bus pods: a publisher on the bus can forge any event.

Report vulnerabilities privately: `SECURITY.md` (GitHub security advisories).
