# Troubleshooting

Start read-only: `helm history`, `helm status`, `kubectl get po,job,events -n <ns>`, controller logs.

| Symptom | Likely cause | Fix |
|---|---|---|
| `exists and cannot be imported into the current release` | Object or CRD created outside this release | Adopt (label plus two annotations) or `--take-ownership` |
| `field is immutable` on a selector | Chart changed selectors (rollouts 1.0/2.0, redis-ha haproxy) | Delete or orphan-delete that workload, upgrade |
| ServiceMonitor or PrometheusRule missing | Rendered without the monitoring API | `--api-versions monitoring.coreos.com/v1` |
| Set value has no effect | Wrong or removed key | Compare with `helm show values`; inspect `helm template` |
| CRD apply fails: annotation too long | Client-side apply of large CRD | Server-side apply |
| argo-workflows upgrade stuck on pre-upgrade hook | CRD installer Job cannot pull image or lacks RBAC | `kubectl get job,po -n <ns>`; logs; mirror image via `crds.upgradeJob.image` |
| argo-cd upgrade stuck on redis secret-init | Hook Job blocked (policy, registry, sidecar injection) | Inspect the Job; use `redisSecretInit.podLabels/podAnnotations` to satisfy admission or disable injection |
| `workflowtaskresults ... is forbidden` | Workflow ServiceAccount lacks executor RBAC | `workflow.serviceAccount.create=true`, correct namespace and `--serviceaccount` |
| EventSource/Sensor never connects | No EventBus | Create one; match `configs.jetstream.versions` exactly |
| redis-ha pods Pending | Fewer than 3 schedulable nodes | Add nodes or disable redis-ha |
| repo-server plugin: missing token file | 10.20.0 automount change | `repoServer.automountServiceAccountToken: true` |
| Argo CD redirect loop behind gateway | TLS terminated upstream but server still on TLS | `configs.params."server.insecure": true` |
| Argo CD CLI fails through ingress | gRPC not proxied | `--grpc-web`, or separate gRPC route |
| Traffic blocked after 10.0.0 | New NetworkPolicies | Adjust or set `global.networkPolicy.create: false` |
| All Argo CD pods restarted on upgrade to 10.17+ | Expected once | none |
| Release left `pending-upgrade` | Interrupted upgrade | Confirm nothing is running, then `helm rollback` to the last deployed revision (mutating) |
