# Authoring

Upstream: `docs/fields.md`, `docs/variables.md`, `docs/walk-through/`, `examples/`.
Validate with `argo lint <file>` (add `--offline` without a cluster). Pin images by tag or digest in real use.

## WorkflowTemplate with DAG, parameters, retries, exit handler

```yaml
apiVersion: argoproj.io/v1alpha1
kind: WorkflowTemplate
metadata:
  name: fan-out-report
spec:
  entrypoint: main
  onExit: notify
  serviceAccountName: report-runner
  activeDeadlineSeconds: 3600
  ttlStrategy:
    secondsAfterSuccess: 3600
    secondsAfterFailure: 86400
  podGC:
    strategy: OnPodSuccess
  securityContext:
    runAsNonRoot: true
    runAsUser: 65532
  arguments:
    parameters:
      - name: count
        value: "3"
  templates:
    - name: main
      parallelism: 2
      dag:
        tasks:
          - name: plan
            template: plan
          - name: work
            depends: plan.Succeeded
            template: work
            arguments:
              parameters:
                - name: shard
                  value: "{{item}}"
            withParam: "{{tasks.plan.outputs.result}}"
          - name: summarize
            depends: work.Succeeded
            template: work
            arguments:
              parameters:
                - name: shard
                  value: "done"
    - name: plan
      script:
        image: cgr.dev/chainguard/wolfi-base  # pin by digest in real use
        command: [sh]
        env:
          - name: COUNT  # parameters reach scripts through env, never by interpolation
            value: "{{workflow.parameters.count}}"
        source: |
          case "$COUNT" in ''|*[!0-9]*) echo "count must be a number" >&2; exit 1;; esac
          n="$COUNT"
          i=0; out=""
          while [ "$i" -lt "$n" ]; do out="$out${out:+,}\"shard-$i\""; i=$((i+1)); done
          echo "[$out]"
    - name: work
      retryStrategy:
        limit: "3"
        retryPolicy: OnTransientError
        backoff:
          duration: "10s"
          factor: 2
          maxDuration: "5m"
      inputs:
        parameters:
          - name: shard
      container:
        image: cgr.dev/chainguard/wolfi-base
        command: [echo]
        args: ["{{inputs.parameters.shard}}"]
        resources:
          requests: {cpu: 100m, memory: 64Mi}
          limits: {memory: 128Mi}
    - name: notify
      container:
        image: cgr.dev/chainguard/wolfi-base
        command: [echo]
        args: ["{{workflow.name}} finished {{workflow.status}}"]
```

Submit (**mutating**): `argo submit --from workflowtemplate/fan-out-report -p count=5`.
Passing untrusted parameter values into `script.source` or `sh -c` is shell injection; pass them as `env` or `args` instead.

## Steps and outputs

```yaml
    - name: pipeline
      steps:
        - - name: gen
            template: write-value
        - - name: use
            template: consume
            when: "{{steps.gen.outputs.parameters.value}} != ''"
            arguments:
              parameters:
                - name: value
                  value: "{{steps.gen.outputs.parameters.value}}"
    - name: write-value
      container:
        image: cgr.dev/chainguard/wolfi-base
        command: [sh, -c]
        args: ["echo hello > /tmp/value"]
      outputs:
        parameters:
          - name: value
            valueFrom:
              path: /tmp/value
              default: ""
```

- `valueFrom` sources: `path`, `jsonPath` / `jqFilter` (resource templates), `parameter`, `expression`, `supplied`, `configMapKeyRef`; `default` as fallback.
- `globalName` exposes an output as `workflow.outputs.parameters.<name>` or `workflow.outputs.artifacts.<name>`.
- Since 4.0.7, an output of a skipped or omitted node is *absent*: provide `valueFrom.default`, an input `default`, or `{{= ... ?? 'x'}}`, or the consumer fails.
- `when`, `withItems`, `withParam`, `withSequence`, `continueOn`, `hooks`, `onExit` apply to tasks and steps.
- `depends` grammar: `A.Succeeded && (B.Failed || C.Skipped)`, also `.Errored`, `.Daemoned`, `.AnySucceeded`, `.AllFailed` (`docs/enhanced-depends-logic.md`).
  Do not mix `depends` with `dependencies` or `continueOn` in one DAG.

## Variables and expressions

- Simple tag `{{workflow.name}}` is substitution. Expression tag `{{= ... }}` is [expr](https://expr-lang.org).
- Hyphenated names need indexing: `steps['my-step'].outputs.result`.
- Helpers: `asInt`, `asFloat`, `toJson`, `jsonpath`, `sprig.*` (not `env`, `expandenv`; `getHostByName` gone since 4.1.8 / 4.0.17).
- Globals: `workflow.{name,namespace,uid,serviceAccountName,parameters.*,labels.*,annotations.*,creationTimestamp,priority,duration,scheduledTime}`;
  in exit handlers also `workflow.status` and `workflow.failures`.
- Node scope: `pod.name`, `retries`, `lastRetry.{exitCode,status,duration,message}`, `item`.

## Retries, timeouts, hooks

- `retryPolicy`: `Always`, `OnFailure` (default), `OnError`, `OnTransientError`. With `expression` and no policy the default becomes `Always`.
- `expression: asInt(lastRetry.exitCode) > 1`. Use `OnError` or `Always` to survive pod deletion (node drain, spot reclaim).
- `activeDeadlineSeconds` (workflow or template) limits runtime; template `timeout` and `pendingTimeout` bound a node.
- `onExit` / `spec.hooks.exit` always runs; other `hooks.<name>` need an `expression` and cannot read the hooked node's outputs.

## Synchronization

```yaml
spec:
  synchronization:
    mutexes:
      - name: deploy-prod
---
# template level, size read from a ConfigMap in the workflow namespace
    - name: limited
      synchronization:
        semaphores:
          - configMapKeyRef: {name: semaphores, key: api-calls}
```

Lists only (`mutexes`, `semaphores`); the singular fields were removed in 4.0. `database: true` mutexes (or `database: {key: ...}` semaphores)
share locks across controllers and clusters through SQL; clocks must be synchronized.

## Memoization

```yaml
    - name: expensive
      inputs:
        parameters: [{name: sha}]
      memoize:
        key: "build-{{inputs.parameters.sha}}"
        maxAge: "24h"
        cache:
          configMap: {name: build-cache}
```

The controller role needs `create` and `update` on `configmaps` (not in the bundled namespace role). The cache ConfigMap needs the label
`workflows.argoproj.io/configmap-type: Cache` and is capped at 1 MiB. Memoize only side-effect-free work, and put every input that matters in the key.

## CronWorkflow

```yaml
apiVersion: argoproj.io/v1alpha1
kind: CronWorkflow
metadata:
  name: nightly-report
spec:
  schedules:
    - "15 2 * * *"
  timezone: Etc/UTC
  concurrencyPolicy: Forbid
  startingDeadlineSeconds: 300
  successfulJobsHistoryLimit: 3
  failedJobsHistoryLimit: 3
  workflowSpec:
    workflowTemplateRef:
      name: fan-out-report
```

Also `suspend`, `when`, `stopStrategy.expression` (`cronworkflow.failed >= 3`). Zones with DST can skip or double a run.
Backfill (**mutating**): `argo cron backfill <name> --start <date> --end <date>`.

## Cluster templates and defaults

- `templateRef: {name: x, template: y, clusterScope: true}` or `workflowTemplateRef: {name: x, clusterScope: true}`.
- Controller `workflowDefaults` applies spec and metadata defaults to every workflow; `spec.templateDefaults` applies to every template.
  Workflow values win.
- Drop-down parameters in the UI use `enum`.
