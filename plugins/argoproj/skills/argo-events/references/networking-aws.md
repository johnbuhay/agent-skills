# Istio ingress for webhooks, and AWS SQS/SNS

## Expose a webhook through Istio

Own the Service (the generated `<name>-eventsource-svc` from `spec.service` is meant for testing). Gateway and hosts below are placeholders; test in non-production.

```yaml
apiVersion: v1
kind: Service
metadata: {name: webhook-ingress, namespace: events}
spec:
  selector: {eventsource-name: webhook}
  ports:
    - {name: http-hook, port: 12000, targetPort: 12000}
---
apiVersion: networking.istio.io/v1
kind: VirtualService
metadata: {name: webhook, namespace: events}
spec:
  hosts: ["hooks.example.com"]
  gateways: ["istio-ingress/public"]
  http:
    - match: [{uri: {exact: /build}}]    # expose only the endpoint, not /health
      timeout: 30s
      retries: {attempts: 0}             # a proxy retry publishes a duplicate event
      route:
        - destination:
            host: webhook-ingress.events.svc.cluster.local
            port: {number: 12000}
```

- TLS terminates at the Gateway. If the pod itself serves TLS (`serverCertSecret`), use a DestinationRule with TLS origination, and set port name/protocol accordingly.
- Provider URL fields (`github.webhook.url`, `sns.webhook.url`, ...) must be the public URL; `endpoint` is appended.
- Do not rewrite bodies or paths: provider signatures cover the body.
- With `STRICT` mTLS the gateway reaches the pod through the sidecar; an AuthorizationPolicy selecting `eventsource-name: webhook` should allow only the gateway principal, plus Prometheus on 7777.
- Sidecar labels and annotations go under `spec.template.metadata`. For bus pods consider excluding injection (`spec.jetstream.metadata` label `sidecar.istio.io/inject: "false"`): the bus already does its own TLS and clustering. This is general Istio practice, not from Argo Events docs.
- Restrict provider source ranges at the edge (WAF or load balancer) in addition to authentication.

## AWS credentials

Resolution order in the code: `roleARN` set, then STS AssumeRole using the pod's default credentials; else `accessKey`/`secretKey` Secrets; else the SDK default chain (IRSA web identity, node role). Prefer IRSA: omit keys, and set `roleARN` only for a second (cross-account) assume.

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: sqs-source
  namespace: events
  annotations:
    eks.amazonaws.com/role-arn: arn:aws:iam::111122223333:role/sqs-source
---
apiVersion: argoproj.io/v1alpha1
kind: EventSource
metadata: {name: orders, namespace: events}
spec:
  replicas: 2
  template:
    serviceAccountName: sqs-source
  sqs:
    created:
      region: us-east-1
      queue: orders-events          # queue name, not URL
      queueAccountId: "111122223333"
      waitTimeSeconds: 20           # 0 means 3
      jsonBody: true
      dlq: true
```

IAM: `sqs:GetQueueUrl`, `sqs:ReceiveMessage`, `sqs:DeleteMessage`, plus `kms:Decrypt` for a KMS-encrypted queue. Restrict the trust policy to `system:serviceaccount:events:sqs-source`. For controllers that add regions, the role trust needs each cluster's OIDC provider.

SQS behaviour: batches of 10 processed one by one, no visibility-timeout extension, so set the timeout above the worst-case time to publish a batch. Configure a redrive policy. Data: `messageId`, `messageAttributes`, `body`.

## SNS

Needs `topicArn`, `region`, `webhook` (public URL). IAM: `sns:Subscribe`, `sns:ConfirmSubscription`, `sns:Unsubscribe`. The pod subscribes on start and calls Unsubscribe on shutdown, so verify the subscription is still confirmed after rollouts. If you do not need push delivery, SNS to SQS plus the `sqs` source avoids public ingress and buffers outages (the SQS `body` is then the SNS envelope unless raw delivery is on).

`sns.stsEndpoint` is **master-only**. Lambda trigger uses the same credential order; IAM `lambda:InvokeFunction`.
