# Developing and contributing

Upstream: `AGENTS.md`, `CONTRIBUTING.md`, `docs/developer-guide/`. Read the root
`AGENTS.md` and the nested one in `ui/`, `server/` or `resource_customizations/`
before editing; they bind AI assistants.

## Layout

| Path | Contents |
| --- | --- |
| `cmd/` | Entrypoints and CLI |
| `controller/` | Reconcile and sync; owns `Application.status` |
| `reposerver/` | Manifest generation only |
| `server/` | API and RBAC; no reconcile loops |
| `applicationset/`, `notification_controller/`, `commitserver/`, `cmpserver/` | Other services |
| `gitops-engine/` | Separate Go module: diff, sync, health |
| `pkg/apis/` | CRD types |
| `resource_customizations/` | Lua health checks and actions |
| `util/`, `common/` | Shared |
| `ui/` | React/TypeScript |
| `manifests/`, `test/e2e/`, `hack/`, `docs/` | |

Related repos: `argoproj/notifications-engine` (notification library; `make
test`, `lint`, `generate`, `catalog`), `argoproj/pkg` (shared Go packages, used
as `github.com/argoproj/pkg/v2`), `argoproj/argo-ui` (UI components, pinned by
commit), `argoproj/argocd-example-apps` (sample sources).

## Build and test

`make <target>` runs in the test-tools container; `<target>-local` uses your
machine. Go version: see `go.mod`.

```bash
make install-codegen-tools-local install-go-tools-local   # once (may use sudo; set BIN= INSTALL_SUDO=)
make build-local
make cli-local
make lint-local
make lint-ui-local
make test-local
make test-local TEST_MODULE=github.com/argoproj/argo-cd/v3/server/project
go test ./util/lua/... -run 'TestLuaHealthScript|TestLuaResourceActionsScript'
(cd gitops-engine && go test ./pkg/sync/...)
make codegen-local          # after API, CLI, manifest or action changes
make start-local            # run all services; use a throwaway cluster (kind, k3d)
goreman run restart repo-server
make start-e2e-local        # then, in another shell:
TEST_FLAGS="-run TestName" make test-e2e-local
make serve-docs-local
```

`make start-local` kills other `goreman` processes and removes
`/tmp/argocd-local`; check your kubectl context first.

## Generated files (never hand-edit)

| Change | Run |
| --- | --- |
| `.proto` | `make protogen-fast` (and `make mockgen` for new RPCs) |
| `pkg/apis/` | `make codegen-local` |
| Mocked interface | `make mockgen` |
| Lua actions | `make actionsdocsgen` |
| Resource icons | `make resourceiconsgen` |
| CLI flags | `make clidocsgen` |
| `manifests/base/` | `make manifests-local` |

## Adding a health check or action

```text
resource_customizations/<group>/<Kind>/
  health.lua  health_test.yaml  testdata/*.yaml
  actions/discovery.lua  action_test.yaml  <action>/action.lua  testdata/*.yaml
```

Use `_` for `*` in wildcard groups. Guard every field; a missing `status` must
not raise. Add one test input per branch.

## Code rules worth knowing

- Wrap errors with `%w`; log with `logrus` (no `fmt.Print*` in services).
- Detached work: `context.WithoutCancel` plus its own timeout.
- Use mockery mocks in `mocks/`.
- Stay compatible across mixed versions during upgrades: gRPC fields, cache
  formats, older CLIs, omitted versus cleared fields.
- Expose new API features in CLI and UI, or say why not.
- Every fix or feature needs a test that fails without it.

## Pull requests

- An open, accepted issue first; check for an existing PR; no drive-by refactors.
- Title prefix: `ci:`, `fix:`, `feat:`, `test:`, `docs:`, `chore:`,
  `refactor:`, `revert:`.
- Complete the PR template truthfully, including how you verified it.
- Pushing, opening PRs and commenting are public actions: get the person's
  approval.
- Release cadence is one minor per quarter; backports:
  `docs/developer-guide/backporting-fixes.md`.
- Report vulnerabilities privately (`SECURITY.md`), never in a public issue.

Importing Argo CD as a Go library needs matching `replace` directives (and, on
3.4/3.5, the `gitops-engine` module at the same commit); see the FAQ.
