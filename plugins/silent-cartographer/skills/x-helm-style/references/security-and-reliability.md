# Security and reliability defaults

Defaults a reviewer should insist on. Each is a value with a safe default,
so users can loosen it knowingly, not discover it missing.

## Pod and container security (Pod Security Standards: restricted)

```yaml
podSecurityContext:
  runAsNonRoot: true
  seccompProfile:
    type: RuntimeDefault
securityContext:
  allowPrivilegeEscalation: false
  readOnlyRootFilesystem: true
  capabilities:
    drop: [ALL]
```

- Writable paths come from `emptyDir` volumes (`/tmp`, cache dirs), declared
  in the template, not left to the user.
- Set `runAsUser` only if the image needs a specific UID. Chainguard images
  run as non-root (UID 65532) by default.
- `automountServiceAccountToken: false` unless the pod calls the
  Kubernetes API. Create the ServiceAccount optionally
  (`serviceAccount.create`, `serviceAccount.name`).
- Images come from values (repository, tag or digest), with configurable
  `imagePullSecrets`. Prefer `cgr.dev/chainguard/...` bases and pin by digest
  in production values.

## Resources

- `requests` for CPU and memory are set by default, sized for the smallest
  sensible deployment and documented as "tune me".
- Set a memory `limit` equal to or modestly above the request. Leave the CPU
  limit off unless the platform requires it; it causes throttling without
  protecting neighbours (requests already do).
- For Go apps, offer `GOMEMLIMIT` from the memory limit; for the JVM, use
  container-aware heap flags. Document this in the README.

## Probes and lifecycle

- `readinessProbe` (can serve traffic), `livenessProbe` (process is stuck;
  must not depend on downstreams) and `startupProbe` for slow starts are
  distinct and configurable.
- Graceful shutdown: `terminationGracePeriodSeconds` greater than the
  preStop sleep plus the app's drain time. A `preStop` sleep of a few
  seconds lets endpoints and the mesh stop routing before SIGTERM handling
  starts. With Istio, coordinate with the sidecar's drain settings, or with
  native sidecars.

## Availability

- PodDisruptionBudget enabled when `replicas > 1` (or with an HPA),
  `maxUnavailable: 1` by default. Never set `minAvailable` equal to
  replicas; that blocks node drains.
- `topologySpreadConstraints` across zones
  (`topology.kubernetes.io/zone`) and hosts, with `whenUnsatisfiable:
  ScheduleAnyway` by default so small clusters still schedule.
- HPA optional (`autoscaling.enabled`). When it is on, omit
  `spec.replicas` from the Deployment so upgrades do not reset the scale.
- Rolling update `maxUnavailable: 0`, `maxSurge: 25%` for request-serving
  workloads.

## RBAC and network

- Use a namespaced Role and RoleBinding before reaching for a ClusterRole.
  No wildcards. List exact verbs and resources, and comment why each is
  needed.
- NetworkPolicy optional (`networkPolicy.enabled`), default-deny ingress
  plus the documented allowances. With Istio, `AuthorizationPolicy` may be
  the platform's preferred control instead; follow the platform.
- Everything namespaced (`namespace: {{ .Release.Namespace }}` is implicit;
  do not hardcode namespaces) unless the chart is explicitly cluster-scoped.

## Observability hooks

- Expose `podAnnotations` and a `serviceMonitor.enabled` (Prometheus
  Operator) gated on
  `.Capabilities.APIVersions.Has "monitoring.coreos.com/v1"`.
- Expose metrics on a named port (`http-metrics`) so mesh and monitoring
  configs reference names, not numbers.

## Checks

- `kube-linter lint` or `trivy config` over the rendered output, when
  installed, catches most of the above.
- A render test asserts the security context on the default values, so a
  regression fails CI.

_Created using Anthropic Claude._
