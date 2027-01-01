# Multi-cluster and EKS authentication

Upstream: `docs/operator-manual/declarative-setup.md` (Clusters, EKS),
`cluster-management.md`.

## Topologies

| Topology | Good | Cost |
| --- | --- | --- |
| One central instance | One view, one config | Large blast radius; holds admin on every cluster; cross-region latency |
| One per region | Regional fault isolation, local API latency | N instances to upgrade |
| One per cluster | No remote credentials | No fleet view |

For multi-region fleets, one instance per region or per environment class,
configured from the same Git, limits the damage of an outage or compromise.
Instances must not manage the same objects; set `installationID` where they share
a cluster.

## Register a cluster

`argocd cluster add <context>` creates a ServiceAccount with a long-lived token
in the target (mutating, broad rights). On EKS prefer IAM, declaratively:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: cluster-prod-eu
  namespace: argocd
  labels:
    argocd.argoproj.io/secret-type: cluster
    region: eu-west-1
    role: workload
    wave: canary
type: Opaque
stringData:
  name: prod-eu
  server: https://<id>.<hash>.eu-west-1.eks.amazonaws.com
  config: |
    {
      "awsAuthConfig": {
        "clusterName": "<eks-cluster-name>",
        "roleARN": "arn:aws:iam::<account-id>:role/<cluster-role>"
      },
      "tlsClientConfig": { "insecure": false, "caData": "<base64 CA>" }
    }
```

Other fields: `namespaces` (limits to those namespaces; cluster-scoped objects
are then ignored unless `clusterResources: "true"`), `project` (project-scoped
cluster), `shard`, `proxyUrl`, and in `config` `qps` / `burst` or
`execProviderConfig` (`argocd-k8s-auth aws --cluster-name <n> --role-arn <arn>`).

## EKS identity chain

1. A **management role** for Argo CD, bound by IRSA or EKS Pod Identity to the
   service accounts `argocd-application-controller`,
   `argocd-applicationset-controller` and `argocd-server`.
   - IRSA: annotate the service accounts `eks.amazonaws.com/role-arn`, restart
     the pods. Trust conditions on `sub` and `aud: sts.amazonaws.com`.
   - Pod Identity: trust `pods.eks.amazonaws.com` for `sts:AssumeRole` and
     `sts:TagSession`; create one association per service account.
2. The management role may `sts:AssumeRole` (plus `sts:TagSession` with Pod
   Identity) each **cluster role**.
3. Each cluster role has no IAM permissions; its trust policy allows the
   management role. The upstream trust example also lets the management role
   assume itself.
4. In each target cluster an **access entry** maps the cluster role to Kubernetes
   rights (the `aws-auth` ConfigMap is deprecated).

Upstream shows `AmazonEKSClusterAdminPolicy`. Narrow it where possible: bind a
Kubernetes group to a ClusterRole with read on everything Argo CD must watch and
write only where it deploys.

## Failure checklist

| Error | Check |
| --- | --- |
| `AccessDenied` on `AssumeRole` | Trust policy and permission policy on both sides; `TagSession` |
| `Unauthorized` from the API server | Access entry missing or wrong principal ARN |
| `forbidden` on list/watch | RBAC too narrow; or set `resource.respectRBAC` in `argocd-cm` |
| Timeouts | Private endpoint routing, security groups from the controller nodes, DNS |
| x509 errors | `caData` stale or wrong |
| Works in UI, not in ApplicationSet | That service account lacks the role |

```bash
argocd cluster list
argocd cluster get <server-url>          # connection state and message
kubectl -n argocd logs statefulset/argocd-application-controller | grep <server-host>
```

Alert on `argocd_cluster_connection_status == 0`.

Rotate credentials of token-based clusters with
`argocd cluster rotate-auth <server>` (mutating). `argocd cluster rm` (mutating)
breaks every app targeting that cluster; delete or retarget apps first.

One unreachable cluster can leave apps `Unknown` and consume controller workers.
Skip it with the `argocd.argoproj.io/skip-reconcile=true` annotation on its
Secret, and remove the annotation afterwards.

`destination.name` survives an endpoint change; `destination.server` does not.
Names must be unique.

In-cluster deployment can be disabled with `cluster.inClusterEnabled: "false"`.
