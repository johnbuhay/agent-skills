# Breaking changes across chart majors

Source: each chart's README "Changelog"/"Upgrading" sections and release annotations. Read every entry between your version and the target, including highlighted minors. Also read the upstream app upgrade notes for each appVersion minor crossed.

## argo-cd

| Chart | Change | Action |
|---|---|---|
| 3.0.0 | Helm v3 required | |
| 4.0.0 | Argo CD 2.3; ApplicationSet and Notifications bundled | Remove separate installs |
| 5.0.0 | Repo credentials value, Deployment-mode controller, `server.additionalApplications/Projects` removed | Keep-annotate those objects, move to argocd-apps |
| 5.2.0 | CRDs moved into templates | Adopt existing CRDs (`operations.md`) |
| 6.0.0 | `server.config`, `server.rbacConfig`, `<component>.args`, per-component log options removed; ingress values reshaped (`hosts` to `hostname`, `paths` to `path`) | Use `configs.cm`, `configs.rbac`, `configs.params` |
| 7.0.0 | `configs.clusterCredentials` list to map | Rewrite |
| 7.9.0 | Redis back to 7.2 | redis-ha may need all pods deleted |
| 8.0.0 | Argo CD 3.0 | Read upstream 2.14 to 3.0 notes |
| 9.0.0 | Defaults under `configs.params` removed; `applicationsetcontroller.policy` default changed from `sync` to empty | Set `sync` explicitly if relied on |
| 9.1.0 | redis-ha selector labels changed | Orphan-delete the haproxy Deployment; see README if using server-side diff |
| 10.0.0 | `global.networkPolicy.create` defaults to true | Verify mesh, gateway, scrapers; or set false |
| 10.13.0 | Headless Service for application controller | Delete a hand-made Service of the same name first |
| 10.17.0 | `helm.sh/chart` removed from pod templates | All pods roll once; fix selectors |
| 10.20.0 | repo-server and Redis no longer automount the SA token | Set `<component>.automountServiceAccountToken: true` for plugins using the API (IRSA unaffected) |

9.1.0 orphan delete (mutating): `kubectl delete deploy argocd-redis-ha-haproxy -n <ns> --cascade=orphan`, upgrade, then clean up orphaned ReplicaSets.

Also 6.10.0 added Redis authentication (hook Job creates `argocd-redis`).

## argo-workflows

| Chart | Change | Action |
|---|---|---|
| 1.0.0 | Argo Workflows 4.0; full CRDs by default | Read upstream v4 upgrade notes. Confirm live CRDs carry the keep annotation before upgrading from 0.x, since templated CRDs leave the release |
| 2.0.0 | Full CRDs installed by `argo-workflows-crdinstaller`; needs app v4.1.0+ | Drop `crds.upgradeJob.crdBaseURL`, `crds.upgradeJob.hostPath` and any kubectl image override |

From the deprecated `argo` chart: `installCRD` removed; `server.createServiceAccount` is `server.serviceAccount.create`; image values split into registry/repository/tag.

## argo-rollouts

| Chart | Change | Action |
|---|---|---|
| 1.0.0 | Helm 3 only; resources renamed to fullname; `securityContext` to `containerSecurityContext`; selector labels changed | Delete the Deployment before upgrading (mutating) |
| 2.0.0 | Dashboard added; component selector label | Delete Deployment and Service before upgrading (mutating) |

## argo-events

| Chart | Change | Action |
|---|---|---|
| 2.0.0 | Cluster-wide by default, webhook added, CRDs in templates | Adopt `eventbus`, `eventsources`, `sensors` CRDs |
| 2.5.0 (minor) | JetStream `latest` moves to NATS 2.14.4 from 2.10.29 | Set `version: 2.10.29` on the EventBus first if not ready. From app v1.9.11 or older, the JetStream store is re-encrypted; do not roll back below v1.9.12 |

## argocd-apps

2.0.0: `applications`, `projects` and others changed from lists to maps. Convert values, then diff: a changed or missing key deletes the object.

## argocd-image-updater

- 1.0.0: app 1.0 redesign around the `ImageUpdater` CRD. Follow upstream migration docs.
- 1.0.3: recommended namespace is now the Argo CD namespace.
- 1.2.0: webhook TLS on by default. To serve plain HTTP set env `DISABLE_TLS` to `"true"` or `--disable-tls`. (The chart README sample shows `"false"`, which leaves TLS on.)
- 1.5.4: `service.externalIPs` must be a list.
