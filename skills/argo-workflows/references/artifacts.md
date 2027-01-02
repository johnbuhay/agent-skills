# Artifacts

Upstream: `docs/configure-artifact-repository.md`, `docs/artifact-repository-ref.md`, `docs/key-only-artifacts.md`,
`docs/walk-through/artifacts.md`, `docs/artifact-plugin.md`.

Drivers: S3 (and compatible), GCS, Azure Blob, OSS, HDFS, git, HTTP, Artifactory, raw, plugin.

## Where the repository comes from

1. Fields on the artifact itself.
2. `spec.artifactRepositoryRef: {configMap: ..., key: ...}`.
3. ConfigMap `artifact-repositories` in the workflow namespace (or managed namespace), default key from the annotation
   `workflows.argoproj.io/default-artifact-repository`.
4. Controller `artifactRepository`.

Prefer key-only artifacts plus a per-namespace `artifact-repositories` ConfigMap.

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: artifact-repositories
  annotations:
    workflows.argoproj.io/default-artifact-repository: default
data:
  default: |
    archiveLogs: true
    s3:
      endpoint: s3.amazonaws.com
      bucket: example-artifacts
      region: us-east-1
      useSDKCreds: true
      keyFormat: "team-a/{{workflow.name}}/{{pod.name}}"
```

## Passing files

```yaml
    - name: main
      dag:
        tasks:
          - name: build
            template: build
          - name: test
            depends: build
            template: test
            arguments:
              artifacts:
                - name: src
                  from: "{{tasks.build.outputs.artifacts.out}}"
    - name: build
      container:
        image: cgr.dev/chainguard/wolfi-base
        command: [sh, -c]
        args: ["mkdir -p /tmp/out && date > /tmp/out/stamp"]
      outputs:
        artifacts:
          - name: out
            path: /tmp/out
    - name: test
      inputs:
        artifacts:
          - name: src
            path: /tmp/src
      container:
        image: cgr.dev/chainguard/wolfi-base
        command: [cat, /tmp/src/stamp]
```

Outputs are tar+gzip by default. `archive: {none: {}}` uploads as is (end directory keys with `/` so GC can delete them);
`archive: {tar: {compressionLevel: 0}}` disables compression. Input `mode: 0755` sets permissions. `optional: true` tolerates absence.

## S3 on EKS

| Method | How | Notes |
|---|---|---|
| IRSA | annotate the workflow ServiceAccount with `eks.amazonaws.com/role-arn`; set `useSDKCreds: true` | Upstream's recommended method |
| EKS Pod Identity | create a pod identity association for the ServiceAccount; set `useSDKCreds: true` | Uses the AWS SDK default chain. Upstream docs do not describe it; test before rollout |
| Assume role | `roleARN` on the S3 config | Base credentials from the SDK chain |
| Static keys | `accessKeySecret`, `secretKeySecret`, optional `sessionTokenSecret` | Avoid; secrets rotate by hand |

With none of `accessKeySecret`, `roleARN` or `useSDKCreds`, the driver falls back to the MinIO IAM provider. Set `useSDKCreds` explicitly.

Who needs the identity:

- **Workflow pod ServiceAccount**: inputs, outputs, archived logs.
- **argo-server ServiceAccount**: artifact downloads and UI uploads (`sso` / `server` modes).
- **Artifact GC pod ServiceAccount**: deletes.

Minimum IAM: `s3:GetObject`, `s3:PutObject` on the prefix, `s3:ListBucket` on the bucket, `s3:DeleteObject` only with artifact GC,
`s3:GetBucketLocation` only if `region` is omitted. With SSE-KMS also grant the matching KMS key actions (AWS requirement).

Isolation: credentials are the boundary, not `keyFormat`. Keys containing `../` are allowed. Give each namespace its own role limited
to its prefix, plus `uploads/<namespace>/*` for UI uploads. Add a bucket lifecycle rule to expire `uploads/`.

## Artifact GC (**destructive** when enabled)

```yaml
spec:
  artifactGC:
    strategy: OnWorkflowDeletion      # or OnWorkflowCompletion, per artifact: Never
    serviceAccountName: artifact-gc
```

The ServiceAccount needs `list`, `watch` on `workflowartifactgctasks` and `patch` on `workflowartifactgctasks/status`.
GC pods are named `<workflow>-artgc-*`. A failed GC leaves the finalizer `workflows.argoproj.io/artifact-gc`, so deletion hangs.
Fix IAM or RBAC first. `artifactGC.forceFinalizerRemoval: true` or `argo delete --force` (**destructive**, orphans objects) are last resorts.
The controller retries starting GC for `ARGO_ARTIFACT_GC_RETRY_WINDOW` (default 60m).

## Log archiving

`archiveLogs: true` in controller config, repository config, workflow or template. Needs an artifact repository.
Without it, logs die with the pod (pod GC, TTL, retry). A cluster log pipeline is the sturdier option.

## Artifact plugins (since 4.0)

gRPC drivers run as init and sidecar containers. Register in controller `artifactDrivers` (name, image), add the same sidecar to
argo-server with a socket at `/tmp/artifact-plugins/<name>/socket`, reference with `plugin: {name, configuration, key}`.
A plugin image runs with your workflow's data and identity; treat it as trusted code. Not supported on Windows.
