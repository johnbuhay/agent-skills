# Architecture

Upstream: `docs/architecture.md`, `docs/workflow-executors.md`, `AGENTS.md`.

## Components

| Component | Role |
|---|---|
| `workflow-controller` | Watches Workflows, templates, pods, task results. Creates pods, evaluates DAG/steps, runs cron, GC and archive workers. Health on `:6060/healthz`, metrics on `:9090/metrics` |
| `argo-server` (`argo server`) | UI and gRPC/HTTP API on `:2746`, artifact download and upload, archive queries, webhooks |
| `argoexec` | Executor image inside every workflow pod |
| `argo` CLI | Talks to the API server directly, or to argo-server when `ARGO_SERVER` is set |

CRDs include `Workflow`, `WorkflowTemplate`, `ClusterWorkflowTemplate`, `CronWorkflow`, `WorkflowEventBinding`,
`WorkflowTaskSet` (controller to agent), `WorkflowTaskResult` (executor to controller) and `WorkflowArtifactGCTask`.

## Workflow pod layout (released default)

1. `init` (argoexec): writes the executor binary and template under `/var/run/argo`, downloads input artifacts and script source.
2. `main` (your image): PID 1 is `argoexec emissary`, which runs your command and records the exit code.
3. `wait` (argoexec sidecar): waits for main, then saves output parameters, artifacts and logs, and reports the task result.

Consequences:

- Without `command` in the template, the controller looks up the image entrypoint (controller `images` cache, then the registry).
  Set `command` explicitly to avoid registry lookups and stale cache results for mutable tags.
- `emissary` exits with code 64 when the wrapper itself fails.
- Outputs can be read from the container base layer. No Docker socket or privilege is needed. `emissary` is the only executor since 3.4.
- An init-less layout exists as an opt-in (`initlessPod.enabled` in controller config). It needs Kubernetes image volumes. Treat it as beta.

## Template types

| Type | Pod? | Notes |
|---|---|---|
| `container` | yes | Kubernetes container spec |
| `script` | yes | `source` written to a file and run by `command`; stdout becomes `outputs.result` |
| `containerSet` | one pod | Multiple containers with `dependencies`; name one `main` for artifacts; requests are summed |
| `resource` | yes | `action` (create, apply, patch, delete and so on) on a manifest, with `successCondition` / `failureCondition` |
| `data` | yes | Declarative listing and filtering of artifacts (`docs/data-sourcing-and-transformation.md`) |
| `suspend` | no | Waits for `argo resume`, or `duration` |
| `http` | agent pod | Response body becomes `outputs.result`; `successCondition` expression |
| `plugin` | agent pod | Executor plugin sidecar in the agent pod |
| `steps` | no | List of lists: outer list is sequential, inner list parallel |
| `dag` | no | Tasks with `depends` or `dependencies` |

Common template fields: `inputs`, `outputs`, `daemon`, `sidecars`, `initContainers`, `volumes`, `retryStrategy`,
`timeout`, `pendingTimeout`, `activeDeadlineSeconds`, `synchronization`, `memoize`, `metrics`, `podSpecPatch`,
`serviceAccountName`, `securityContext`, `parallelism`, `failFast`, `priorityClassName`.

Tasks can define a template `inline` (one level only).

## State and size

- Node status is stored in `.status.nodes`. When the object nears the etcd limit it is compressed into `.status.compressedNodes`
  (gzip by default; `zstd` or `brotli` since 4.1 via `WORKFLOW_COMPRESSION_ALGORITHM`), then offloaded to SQL if configured.
- Anything that reads large workflows directly with `kubectl` sees compressed or missing node status. Use the CLI with `ARGO_SERVER`.

## Template resolution

`templateRef` (one template) and `workflowTemplateRef` (whole spec) are resolved by the controller and cached in `.status.storedTemplates`,
so edits to a `WorkflowTemplate` generally do not change a run already in progress. Under `templateReferencing: Secure`
a change to the referenced template errors the running workflow.
