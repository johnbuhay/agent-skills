# Pipelines, plugins and SDKs

Upstream: `docs/use-cases/`, `docs/events.md`, `docs/webhooks.md`, `docs/executor_plugins.md`, `docs/client-libraries.md`.

## CI/CD

- Shape: checkout (git input artifact or shared PVC), test, build, scan, publish, promote.
- Trigger with Argo Events, argo-server `WorkflowEventBinding` / webhooks, or a pipeline calling `argo submit` with a token.
- Build images without privilege (rootless BuildKit or similar).
- Let delivery go through GitOps: the workflow commits the new tag; Argo CD deploys. Avoid broad `resource` apply rights.
- Approval gate: `suspend: {}`, resumed by someone whose RBAC allows it. Kubernetes RBAC does not separate "approve" from
  other workflow edits, so check who else holds that verb.
- One deploy at a time: mutex per environment. Cleanup and status reporting in `onExit`.
- `volumeClaimTemplates` for workspace; watch zone affinity of block volumes.
- Cache dependencies on volumes or artifacts; use `memoize` keyed on a commit SHA only for pure steps.

## Data and ML pipelines

- Fan out with `withParam` over a generated list; bound with template `parallelism`.
- Keep lists and results small: parameters and node status live in the Workflow object. Pass large data by reference (object keys).
- Very wide runs: batch items per pod, or split into child workflows (a `resource` template creating a `Workflow`,
  see `docs/workflow-of-workflows.md`) so no single object grows past limits.
- `containerSet` shares one pod and `emptyDir` for tight stages.
- `data` templates list and filter object storage keys.
- Make steps idempotent: write to a run-specific prefix, publish atomically at the end.
- Spot capacity: `nodeSelector` / tolerations plus `retryStrategy` with `OnError`.
- Backfills: `argo cron backfill` or a parameterized workflow with a semaphore.
- `daemon: true` for a service needed only during the run (test database).

## Executor plugins

- Template type `plugin`, served by an HTTP sidecar in the agent pod at `/api/v1/template.execute`, verifying the token in `/var/run/argo/token`.
- Enable on the controller: `ARGO_EXECUTOR_PLUGINS=true` (global ConfigMaps) and/or `ARGO_WORKFLOW_LEVEL_EXECUTOR_PLUGINS=true`
  (defined in the workflow spec; lets submitters add sidecars, so leave off unless needed).
- `argo executor-plugin build <dir>` turns `plugin.yaml` into a ConfigMap.
- Catalogue: `docs/plugin-directory.md`. Third-party plugins run with workflow data: review them.

## SDKs

| Option | Status |
|---|---|
| Hera (`argoproj-labs/hera`) | Recommended Python SDK |
| Go | `github.com/argoproj/argo-workflows/v4` (`pkg/client`, `pkg/apiclient`); see `docs/go-sdk-guide.md` |
| Java | generated, community supported (`sdks/java`) |
| TypeScript (Juno) | community project |
| Old `argo-workflows` PyPI package | removed from the repo in 4.0 |
| REST | OpenAPI spec in `api/openapi-spec/` |

Hera example as given upstream (check the Hera release you install for compatibility with your server):

```python
from hera.workflows import DAG, Workflow, script


@script()
def echo(message: str):
    print(message)


with Workflow(generate_name="dag-diamond-", entrypoint="diamond") as w:
    with DAG(name="diamond"):
        a = echo(name="A", arguments={"message": "A"})
        b = echo(name="B", arguments={"message": "B"})
        c = echo(name="C", arguments={"message": "C"})
        d = echo(name="D", arguments={"message": "D"})
        a >> [b, c] >> d

w.create()  # mutating: submits; needs a configured Argo Server host and token
```

For GitOps, render YAML from the SDK and lint it in CI instead of submitting from the build.
