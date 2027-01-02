# Kubernetes and platform tooling in Go

Go is the language of Kubernetes; for anything that talks to the API server
beyond a one-off `kubectl` pipeline, write Go.

## Choosing the level

| Task | Use |
|---|---|
| Read or patch a few objects from a CLI | `client-go` typed clientset or `controller-runtime` `client.Client` |
| Watch and react to changes | `controller-runtime` reconciler (kubebuilder scaffold) |
| New API (CRD) with a controller | kubebuilder (`kubebuilder init`, `create api`) |
| Generic tooling over any kind | `dynamic` client + `unstructured`, or `client.Client` with `unstructured.Unstructured` |
| kubectl-like CLI | `cobra` + `k8s.io/cli-runtime` (`genericclioptions` gives `--kubeconfig`, `--context`, `-n`) |

Keep `k8s.io/*` modules on the same minor version as each other and close to
the cluster version; `controller-runtime` dictates which.

## Reconcilers

```go
func (r *Reconciler) Reconcile(ctx context.Context, req ctrl.Request) (ctrl.Result, error) {
	log := logf.FromContext(ctx)
	var obj v1.Widget
	if err := r.Get(ctx, req.NamespacedName, &obj); err != nil {
		return ctrl.Result{}, client.IgnoreNotFound(err)
	}
	// 1. handle deletion / finalizers
	// 2. compute desired state from spec
	// 3. create or patch owned objects (controllerutil.CreateOrPatch, SetControllerReference)
	// 4. update status conditions (meta.SetStatusCondition), using the status subresource
	return ctrl.Result{}, nil
}
```

- Level-triggered and idempotent: reconcile from current state every time,
  never from the event that triggered it. Safe to run twice; safe to crash at
  any line.
- Return an error to retry with backoff; `RequeueAfter` only for time-based
  work. Do not loop or sleep inside Reconcile.
- Read from the cache (the default client); use the API reader only when you
  must see your own write immediately. Handle conflicts by returning the error
  and letting the next reconcile retry.
- Patch, do not update whole objects you do not own; server-side apply with a
  field manager name for owned resources.
- Owner references for garbage collection; finalizers only for external
  resources (AWS, DNS) and always removable.
- Status: `observedGeneration` plus standard `Conditions` (`Ready`,
  `Progressing`, `Degraded`).
- Leader election on for anything with more than one replica.
- RBAC markers (`// +kubebuilder:rbac:...`) at least privilege; regenerate
  manifests with `make manifests`.

## Testing controllers

- Unit-test the pure "desired state" functions with table tests.
- `envtest` runs a real API server and etcd locally for reconciler tests; use
  `Eventually` style polling (Gomega is the kubebuilder default; stdlib loops
  with a deadline are fine).
- Fake client (`sigs.k8s.io/controller-runtime/pkg/client/fake`) for quick
  tests; it does not enforce validation, defaulting or status subresources, so
  keep envtest coverage for those.
- End-to-end on `kind` in CI for install and upgrade paths.

## CLIs that operate on clusters

- Default to a dry run. Explain when a server-side dry run contacts the
  cluster. Require `--yes` to apply, print the context and namespace, and
  document these safeguards in `--help`. Print one line per item.
- Respect `--context` and never default to "whatever is current" for
  destructive actions; require an explicit context.
- Use `cli-runtime` printers for `-o yaml|json|name`.
- Bound concurrency across clusters and namespaces (`errgroup.SetLimit`), and
  respect client-side throttling (`rest.Config.QPS`, `Burst`).

## AWS from Go (EKS fleet)

- `aws-sdk-go-v2`: `config.LoadDefaultConfig(ctx, config.WithRegion(r))` once,
  pass `aws.Config` or clients down. Paginators (`NewListXPaginator`) for
  lists; waiters for state changes.
- Credentials from the default chain (SSO profile locally, IRSA or Pod
  Identity in cluster). Never read or embed keys.
- Wrap the SDK behind a small consumer interface for tests
  (`type describeClusters interface{ DescribeCluster(...) }`).

## Istio and Envoy

- Use `istio.io/client-go` typed clients for Istio CRDs; validate with
  `istioctl analyze` in tests or CI rather than reimplementing validation.
- Envoy filters in Go (`envoyproxy/go-control-plane`) only when Lua/Wasm or
  existing filters cannot do it; they need a careful performance review.

_Created using Anthropic Claude._
