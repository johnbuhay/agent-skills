# Development and contributing

Upstream: `AGENTS.md` (and the nested ones), `docs/running-locally.md`, `docs/CONTRIBUTING.md`, `Makefile`.

Clone to `$GOPATH/src/github.com/argoproj/argo-workflows`; other paths break code generation.

## Layout

| Path | Content |
|---|---|
| `cmd/workflow-controller`, `cmd/argo`, `cmd/argoexec` | entrypoints |
| `workflow/controller` | reconciliation (`operator.go`, `workflowpod.go`, `pod/`) |
| `workflow/executor` | argoexec behaviour, `emissary` |
| `workflow/{validate,templateresolution,artifacts,sync,cron,common,metrics,hydrator}` | shared layers |
| `server/` | API server, auth, archive |
| `persist/sqldb` | archive and offload storage, migrations |
| `pkg/apis`, `pkg/client`, `pkg/apiclient` | API types and clients (module `/v4`) |
| `ui/` | React UI |
| `manifests/`, `examples/`, `docs/`, `test/e2e`, `hack/`, `sdks/` | install, samples, docs, tests, tooling |

## Commands

| Task | Command |
|---|---|
| CLI, controller, executor | `make cli`, `make controller`, `make dist/argoexec` |
| Unit tests | `make test`; one: `KUBECONFIG=/dev/null go test -run TestName ./workflow/controller/` |
| Local stack (k3d + Tilt) | `make k3d-up`, `make start` (`PROFILE=minimal|mysql|postgres|sso|plugins|telemetry`), `make k3d-down` |
| E2E | with the stack up, `make test-<buildtag>` (for example `make test-api`); one test: `make TestArtifactServer` |
| Lint | `make lint` (rewrites files; commit the fixes) |
| Codegen | `make codegen -B` |
| Before a PR | `make pre-commit -B` (codegen, lint, docs) |
| Feature note | `make feature-new`, `make features-validate` |

UI in the local stack is on `:8080`, server `:2746`, metrics `:9090`. Docker Desktop's built-in Kubernetes does not enforce RBAC; do not test with it.
`make start` and e2e targets **change the current cluster**: check `kubectl config current-context` first.

## Rules that fail CI

- Never hand-edit generated files (`pkg/client`, `*.pb.go`, deepcopy, OpenAPI and swagger, CRDs, `manifests/*install*.yaml`, mocks, some docs).
- `examples/` are validated by unit tests.
- New environment variables must be documented in `docs/environment-variables.md`.
- Use the repo's `util/logging` (context-aware), and `util/errors.IsTransientErr` for retry decisions.

## Contributing

- Sign off commits (DCO), Conventional Commit messages, reference the issue (`fix: ... Fixes #123`).
- `feat:` changes need a feature file and ideally a discussed issue first.
- Tests (unit or e2e) are expected.
- Declare generative AI use in the PR template's AI section, per the Argo project policy.
- Backports: maintainers apply `cherry-pick/x.y` labels.
- Roles and triage labels (`P0` to `P3`) are described in `docs/CONTRIBUTING.md`; discussion in CNCF Slack and GitHub Discussions.

## Working on behaviour

- Start with the controller's nested `AGENTS.md`. Readers outside the controller must hydrate offloaded or compressed node status.
- `workflow/validate` is shared by lint, submit and controller: change once.
- The default branch may carry large refactors not yet released. For a bug in production, check out the release tag you run.
