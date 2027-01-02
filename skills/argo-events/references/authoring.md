# Authoring manifests

Validate offline before applying (checks EventSource and Sensor documents only, same validation as the controller). Release binaries are Linux-only, so elsewhere use the image:

```bash
docker run --rm -v "$PWD:/w" quay.io/argoproj/argo-events:v1.9.14 lint --strict -R /w/manifests
```

Field reference: `docs/APIs.md`. Working examples: `examples/event-sources/`, `examples/sensors/`.

## EventBus (JetStream)

```yaml
apiVersion: argoproj.io/v1alpha1
kind: EventBus
metadata:
  name: default
spec:
  jetstream:
    version: "2.14.4"        # required; must exist in the controller ConfigMap
    replicas: 3              # 1 or >= 3; 2 is rejected
    persistence:
      storageClassName: gp3
      accessMode: ReadWriteOnce
      volumeSize: 20Gi
    affinity:
      podAntiAffinity:
        requiredDuringSchedulingIgnoredDuringExecution:
          - topologyKey: topology.kubernetes.io/zone
            labelSelector:
              matchLabels:
                controller: eventbus-controller
                eventbus-name: default
```

With `replicas: 1`, also set `streamConfig` to `replicas: 1` (the default stream replica count is 3).

## Webhook EventSource plus Sensor submitting a Workflow

```yaml
apiVersion: argoproj.io/v1alpha1
kind: EventSource
metadata:
  name: webhook
spec:
  webhook:
    build:
      port: "12000"
      endpoint: /build
      method: POST
      authSecret:            # Secret created out of band
        name: webhook-token
        key: token
---
apiVersion: argoproj.io/v1alpha1
kind: Sensor
metadata:
  name: build
spec:
  template:
    serviceAccountName: build-sensor
  dependencies:
    - name: push
      eventSourceName: webhook
      eventName: build
      filters:
        data:
          - path: body.ref
            type: string
            value: ["^refs/heads/main$"]
  triggers:
    - atLeastOnce: true
      retryStrategy:
        steps: 3
        duration: 2s
        factor: 2
      template:
        name: submit-build
        k8s:
          operation: create
          source:
            resource:
              apiVersion: argoproj.io/v1alpha1
              kind: Workflow
              metadata:
                generateName: build-
              spec:
                workflowTemplateRef:
                  name: build
                arguments:
                  parameters:
                    - name: revision
                      value: unset
          parameters:
            - src:
                dependencyName: push
                dataKey: body.after
              dest: spec.arguments.parameters.0.value
```

`atLeastOnce`, `retryStrategy`, `rateLimit`, `policy`, `parameters` and `dlqTrigger` sit on the trigger entry, beside `template`, not inside it.

## Submit from an existing WorkflowTemplate or CronWorkflow

```yaml
      template:
        name: submit-from
        argoWorkflow:
          operation: submit-from
          args: ["-p", "revision=unset"]
          source:
            resource:
              apiVersion: argoproj.io/v1alpha1
              kind: WorkflowTemplate     # or CronWorkflow; others are rejected
              metadata:
                name: build
      parameters:                        # trigger level: dest is relative to template
        - src:
            dependencyName: push
            dataTemplate: "revision={{ .Input.body.after }}"
          dest: argoWorkflow.args.1
```

The `argoWorkflow` trigger shells out to the `argo` CLI bundled in the image (v4.1.7 in v1.9.14) using the Sensor's ServiceAccount. Check CLI/server version compatibility with your Workflows install.

## Workflows integration notes

- Two ServiceAccounts: the Sensor's (creates the Workflow) and the Workflow's own `spec.serviceAccountName` (runs the pods; needs `workflowtaskresults` create and patch).
- A namespace-less object is created in the Sensor's namespace.
- Created objects get labels `events.argoproj.io/sensor`, `.../trigger`, `.../action-timestamp`.
- Use `generateName`, or a deterministic `name` built from an event field so redelivery fails with AlreadyExists instead of running twice (then the trigger counts as failed; decide whether that is acceptable).
- `policy.k8s.labels` (for example `workflows.argoproj.io/phase: Succeeded`) makes the Sensor wait on the result, with `backoff` and `errorOnBackoffTimeout`. It blocks processing when `atLeastOnce` is true.
- To react to Workflow state, use a `resource` EventSource on `workflows` (see eventsources.md).
