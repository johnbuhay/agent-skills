# Traffic routing

Upstream: `docs/features/traffic-management/`. Source: `rollout/trafficrouting*`.

## Contents

Istio host-level; Istio subset-level; Istio details; header and mirror routes;
ALB; other routers and plugins.

## Istio, host-level

The controller rewrites each Service selector with a pod template hash and sets
route weights in the VirtualService.

```yaml
apiVersion: v1
kind: Service
metadata: {name: web-stable}
spec:
  selector: {app: web}
  ports: [{name: http, port: 80, targetPort: 8080}]
---
apiVersion: v1
kind: Service
metadata: {name: web-canary}
spec:
  selector: {app: web}
  ports: [{name: http, port: 80, targetPort: 8080}]
---
apiVersion: networking.istio.io/v1
kind: VirtualService
metadata: {name: web}
spec:
  hosts: [web.example.com]
  gateways: [istio-system/public]
  http:
    - name: primary
      route:
        - destination: {host: web-stable}
          weight: 100
        - destination: {host: web-canary}
          weight: 0
```

Rollout side: `canaryService: web-canary`, `stableService: web-stable`,
`trafficRouting.istio.virtualService: {name: web, routes: [primary]}`.

Caveat for mesh (east-west) callers: they must address a host covered by this
VirtualService (include `mesh` in `gateways` and the in-cluster name in `hosts`),
and the route's destinations are the two version Services. Calls that go straight
to some other Service name bypass the split.

## Istio, subset-level

One Service (never modified), one VirtualService with `subset` destinations, one
DestinationRule whose subset labels the controller rewrites.

```yaml
apiVersion: networking.istio.io/v1
kind: DestinationRule
metadata: {name: web}
spec:
  host: web
  subsets:
    - name: stable
      labels: {app: web}
    - name: canary
      labels: {app: web}
---
apiVersion: networking.istio.io/v1
kind: VirtualService
metadata: {name: web}
spec:
  hosts: [web]
  http:
    - name: primary
      route:
        - destination: {host: web, subset: stable}
          weight: 100
        - destination: {host: web, subset: canary}
          weight: 0
```

```yaml
trafficRouting:
  istio:
    virtualService: {name: web, routes: [primary]}
    destinationRule:
      name: web
      stableSubsetName: stable
      canarySubsetName: canary
```

- No `canaryService` or `stableService`.
- The controller adds `rollouts-pod-template-hash` to the subset labels and marks
  the DestinationRule with `argo-rollouts.argoproj.io/managed-by-rollouts`.
- It delays relabelling subsets until the ReplicaSets involved are available
  (log: `delaying destination rule switch`).
- `additionalSubsetNames` lists extra subsets whose weight you manage; it is taken
  out of the stable share (present in v1.11.0).

## Istio details

- `routes` may be omitted only when the VirtualService has exactly one HTTP route.
  `tlsRoutes` (match `port` / `sniHosts`) and `tcpRoutes` (match `port`) exist too.
- Each referenced route must contain both destinations, or the Rollout reports an
  error.
- VirtualService in another namespace: `name: web.NAMESPACE`. Several:
  `virtualServices:` list instead of `virtualService`.
- Without a sidecar (or ambient equivalent support, not verified) callers follow
  plain Kubernetes Service balancing, not the weights.
- API version used by the controller defaults to `v1alpha3`; change with
  `--istio-api-version`. Manifests may be written as `v1`.
- Raise `scaleDownDelaySeconds` above the 30s default if config propagation in a
  large mesh is slow.
- **Split primary and remote clusters:** a Secret labelled
  `istio.argoproj.io/primary-cluster: "true"` in the controller's cluster holds a
  kubeconfig for the config cluster; its ServiceAccount needs get, list, watch,
  update and patch on virtualservices and destinationrules. It is a credential:
  see [security.md](security.md). The upstream page shows how to generate it.
- **Ping-pong** (`pingPong: {pingService, pongService}`) swaps which Service is
  stable instead of rewriting selectors at promotion, which helps long-lived
  connections and ALB plus Istio setups. Current stable:
  `.status.canary.stablePingPong`.

## Header and mirror routes

Supported: header routes on Istio, ALB, APISIX and plugins that implement them;
mirroring on Istio and plugins that implement it.

```yaml
strategy:
  canary:
    canaryService: web-canary
    stableService: web-stable
    trafficRouting:
      managedRoutes:           # order = precedence, placed above your routes
        - name: by-header
        - name: shadow
      istio:
        virtualService: {name: web, routes: [primary]}
    steps:
      - setCanaryScale: {replicas: 1}
      - setHeaderRoute:
          name: by-header
          match:
            - headerName: x-canary
              headerValue: {exact: "true"}   # exactly one of exact|prefix|regex
      - pause: {}
      - setHeaderRoute: {name: by-header}    # no match = remove
      - setCanaryScale: {weight: 100}
      - setMirrorRoute:
          name: shadow
          percentage: 10
          match:
            - method: {exact: GET}
              path: {prefix: /}
      - pause: {duration: 10m}
      - setMirrorRoute: {name: shadow}
      - setCanaryScale: {matchTrafficWeight: true}
      - setWeight: 20
      - pause: {}
```

- A header or mirror step does not wait; follow it with a `pause`.
- It needs canary pods, so scale them first when the weight is 0.
- Managed routes are removed on completion and abort. Never list a hand-written
  route in `managedRoutes`.
- Mirrored requests are real requests: mirror only idempotent traffic unless the
  canary has isolated dependencies.
- Conditions inside one mirror `match` entry are ANDed; entries are ORed.

## ALB (AWS Load Balancer Controller)

```yaml
trafficRouting:
  alb:
    ingress: web            # or ingresses: [...]
    servicePort: 80
    rootService: web-root   # optional; required with pingPong
    stickinessConfig: {enabled: true, durationSeconds: 3600}
```

The Ingress backend names `rootService` (or the stable Service) with port
`use-annotation`. The controller writes
`alb.ingress.kubernetes.io/actions.<service>` and tracks ownership in
`rollouts.argoproj.io/managed-alb-actions`.

- Weight changes are asynchronous. `--aws-verify-target-group` makes the
  controller check ALB state; it needs `AWS_REGION` and `elasticloadbalancing`
  Describe permissions (IRSA or pod identity, read-only).
- IP-mode targets: use readiness gates, and ping-pong because selector swaps
  defeat gate injection.
- Custom classes: `--alb-ingress-classes` (repeatable).

## Other routers and plugins

| Router | Note |
| --- | --- |
| NGINX | `nginx.stableIngress` or `stableIngresses`; creates a canary Ingress |
| Traefik | `weightedTraefikServiceName`; default API group is `traefik.io` since v1.10 |
| SMI | TrafficSplit; the SMI spec is archived, avoid for new work |
| APISIX, Ambassador, App Mesh | built in; see their docs |
| Gateway API, others | plugins; upstream takes no new built-in routers |

Plugins are declared in the `argo-rollouts-config` ConfigMap in the controller
namespace, then restart the controller (mutating):

```yaml
data:
  trafficRouterPlugins: |-
    - name: "example-org/router"                  # must match the plugin's name
      location: "file:///home/argo-rollouts/bin/router"   # or https://
      sha256: "<checksum>"
```

Use as `trafficRouting.plugins.<name>: {...}`. `metricProviderPlugins` and
`stepPlugins` (alpha) work the same way; a step plugin entry accepts
`disabled: true` to skip its steps everywhere. An unreachable or missing plugin
stops the controller from starting.
