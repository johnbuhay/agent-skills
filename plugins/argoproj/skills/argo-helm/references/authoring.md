# Values patterns

Check keys against `helm show values <chart> --version <v>`; unknown keys are ignored.

## HA

argo-cd (needs at least 3 nodes because redis-ha uses hard anti-affinity):

```yaml
redis-ha:
  enabled: true
controller:
  replicas: 1        # >1 means cluster sharding, not failover
  pdb: {enabled: true, maxUnavailable: 1}
server:
  autoscaling: {enabled: true, minReplicas: 2}
  pdb: {enabled: true, minAvailable: 1}
repoServer:
  autoscaling: {enabled: true, minReplicas: 2}
  pdb: {enabled: true, minAvailable: 1}
applicationSet:
  replicas: 2
```

Without HPA, set `server.replicas: 2` and `repoServer.replicas: 2`. External Redis: `externalRedis.host` with `externalRedis.existingSecret`. `redis.tls` covers the single-node Redis only.

argo-workflows:

```yaml
controller:
  replicas: 2        # hot standby
  pdb: {enabled: true, minAvailable: 1}
server:
  autoscaling: {enabled: true, minReplicas: 2}
  pdb: {enabled: true, minAvailable: 1}
```

argo-rollouts: `controller.replicas` defaults to 2; add `controller.pdb.enabled: true`. argo-events: `controller.replicas: 2`, `controller.pdb.enabled: true`.

## CRDs

```yaml
# argo-cd, argo-events, argocd-image-updater
crds: {install: true, keep: true}
# argo-rollouts
installCRDs: true
keepCRDs: true
# argo-workflows
crds:
  install: true
  keep: true       # applies to templated CRDs
  full: true       # hook Job with quay.io/argoproj/argo-workflows-crdinstaller
```

For argo-workflows, mirror the installer image for restricted registries (`crds.upgradeJob.image.registry`). `crds.annotations` applies only when `full: false`.

## Ingress (argo-cd, AWS ALB)

```yaml
global:
  domain: argocd.example.com
configs:
  params:
    server.insecure: true
server:
  ingress:
    enabled: true
    controller: aws            # adds a gRPC service
    ingressClassName: alb
    annotations:
      alb.ingress.kubernetes.io/scheme: internal
      alb.ingress.kubernetes.io/target-type: ip
      alb.ingress.kubernetes.io/listen-ports: '[{"HTTP":80},{"HTTPS":443}]'
      alb.ingress.kubernetes.io/ssl-redirect: '443'
    aws:
      serviceType: ClusterIP
      backendProtocolVersion: GRPC
```

TLS passthrough uses `server.certificate.enabled: true` plus `server.ingress.tls: true`. (The chart README sample puts `certificate:` at the top level, which is not a chart key.) Gateway API: `server.httproute`, `server.grpcroute` (experimental).

## Istio

The charts render no Gateway or VirtualService. Supply them through `extraObjects` or your mesh repo.

```yaml
configs:
  params:
    server.insecure: true      # gateway terminates TLS
global:
  domain: argocd.example.com
extraObjects:
  - apiVersion: networking.istio.io/v1
    kind: VirtualService
    metadata: {name: argocd-server, namespace: argocd}
    spec:
      hosts: [argocd.example.com]
      gateways: [istio-ingress/public]   # your Gateway
      http:
        - route:
            - destination:
                host: argocd-server.argocd.svc.cluster.local
                port: {number: 80}
```

- The CLI uses gRPC on the same port. If it fails through the gateway, use `argocd --grpc-web`, or expose an h2c port with `server.service.servicePortHttp2` and `servicePortHttp2AppProtocol: http2` and route gRPC to it.
- `global.networkPolicy.create` is true by default. Check that the policies admit your gateway and mesh traffic.
- argo-rollouts traffic routing RBAC for Istio is on by default (`providerRBAC.providers.istio`).
- Upstream subpath example: argo-cd `docs/operator-manual/ingress.md`, Istio section.
- For argo-workflows set `server.ingress` or `server.httproute`, or your own VirtualService to the server Service.

## Metrics and ServiceMonitor

Requires the Prometheus Operator CRDs.

```yaml
# argo-cd: repeat for controller, server, repoServer, applicationSet, notifications
controller:
  metrics:
    enabled: true
    serviceMonitor: {enabled: true, additionalLabels: {release: prometheus}}
    rules: {enabled: false}       # PrometheusRule, controller only
# argo-rollouts
controller:
  metrics:
    enabled: true
    serviceMonitor: {enabled: true}
# argo-workflows
controller:
  metricsConfig: {enabled: true}
  serviceMonitor: {enabled: true}
# argo-events
controller:
  metrics:
    enabled: true
    serviceMonitor: {enabled: true}
# argocd-image-updater (metrics served over https on 8443)
metrics:
  enabled: true
  serviceMonitor: {enabled: true}
```

The `release:` label value is an example; match your Prometheus selector.

## argocd-apps

Top-level keys `applications`, `projects`, `applicationsets` are maps keyed by object name (`itemTemplates` generates from lists).

```yaml
projects:
  team-a:
    namespace: argocd
    sourceRepos: ['https://github.com/example/team-a-deploy.git']
    destinations:
      - {server: https://kubernetes.default.svc, namespace: team-a}
applications:
  team-a-web:
    namespace: argocd
    project: team-a
    source:
      repoURL: https://github.com/example/team-a-deploy.git
      targetRevision: main
      path: web
    destination: {server: https://kubernetes.default.svc, namespace: team-a}
    syncPolicy:
      automated: {prune: false, selfHeal: true}
```

Add `finalizers: [resources-finalizer.argocd.argoproj.io]` only when deleting the Application should delete its workloads.

## extraObjects

A list, or a map (maps merge across values files, lists replace).
