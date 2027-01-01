# Troubleshooting

Read-only checks first (SKILL.md triage). `describe` shows the condition reason.

| Symptom | Likely cause and check |
|---|---|
| Nothing is created for an ES or Sensor | controller logs; in namespaced mode, wrong managed namespace |
| Condition `EventBusNotReady` or no pods | no EventBus of that name in the namespace; `describe eventbus` |
| `InvalidEventSource` | duplicate event name, or LB and A/P types mixed in one object, or a type-specific validation error |
| EventBus rejected | JetStream `version` missing, or `replicas: 2` |
| EventBus pods Pending | required anti-affinity with too few nodes/zones; PVC StorageClass |
| Stream creation errors with 1 replica | `streamConfig` `replicas` still 3 |
| Published, Sensor silent | `eventSourceName`/`eventName` mismatch; different `eventBusName`; filter dropped it (debug log); Sensor created after the event |
| Fires only after a second event, or with stale data | `&&` conditions holding old partial matches; add `conditionsReset` |
| Some events skipped after redeploy | Sensor, trigger or dependency renamed (new consumer), or retention exceeded |
| Trigger runs twice | at-least-once redelivery; source redelivery (SQS visibility timeout); `||` matching two sources; two regions active |
| Failure never retried, DLQ never runs | `atLeastOnce` not true |
| HTTP trigger "succeeds" on 4xx/5xx | no `policy.status.allow` |
| `failed to execute trigger` ... `forbidden` | Sensor ServiceAccount missing verbs (security.md) |
| `unable to resolve '<dep>' parameter value` | `dataKey` wrong (webhook fields are under `body.`; queue sources need `jsonBody: true`); add `value` |
| `event data is not valid JSON` / empty fields | non-JSON payload; check `Content-Type` sent to the webhook |
| Data filter matches too much | unanchored regex, or `!=` with several values |
| Standby pods log "Not the LEADER" | normal in A/P |
| Pod exits `leader lost` repeatedly | bus or API server unstable; Lease RBAC missing with k8s election |
| Sensor exits `Eventbus auth config file changed` | expected restart after credential rotation |
| JetStream consumer/KV errors after the bus was recreated | fixed in v1.9.13 (streams and KV recreated on Sensor connect); otherwise restart the Sensor pods (mutating) |

## Webhook responses

| Response | Meaning |
|---|---|
| connection refused | wrong Service selector or port; no `spec.service` and no own Service |
| 401 | `authSecret` set; header must be `Authorization: Bearer <token>` |
| 400 method or body error | method differs from `method`; body over `maxPayloadSize` (default 1048576) |
| 500 `failed to record event` | publish to the bus failed; check the EventBus, and size: JetStream default max payload is 1MB including headers and envelope |
| 404 | path differs from `endpoint` |

`GET /health` on each webhook port returns OK without authentication; it does not prove the bus is reachable.

Test without ingress (sends a real event, so it fires real triggers):

```bash
kubectl -n $NS port-forward deploy/$(kubectl -n $NS get deploy -l eventsource-name=$ES -o jsonpath='{.items[0].metadata.name}') 12000:12000
curl -sv -H 'Content-Type: application/json' -H "Authorization: Bearer $TOKEN" -d '{"probe":true}' localhost:12000/build
```

To see exactly what a Sensor receives, add a second Sensor with a `log` trigger on the same dependency (mutating, and it logs payloads).

## Debug logging (mutating: restarts the pod)

```yaml
spec:
  template:
    container:
      env:
        - {name: LOG_LEVEL, value: debug}
```

More: `docs/FAQ.md`. For bugs, collect object YAML, controller and pod logs, and the versions, with secrets and payload data removed.
