# Sensors: dependencies, filters, conditions, parameters, triggers

## Dependencies and conditions

- `dependencies[]`: `name`, `eventSourceName`, `eventName`, optional `filters`, `filtersLogicalOperator`, `transform`.
- `template.conditions`: boolean expression over dependency names with `&&`, `||`, parentheses. Omitted means **all** dependencies.
- With `&&`, earlier events are stored (JetStream KV bucket named after the Sensor, or Kafka trigger topic) until the expression is true, then cleared.
- `template.conditionsReset` discards stale partial matches on a schedule:

```yaml
      template:
        conditions: "build && approval"
        conditionsReset:
          - byTime: {cron: "0 0 * * *", timezone: "UTC"}   # 5-field cron
```

## Transform

Runs before filters, on `data` only. Either `transform.jq` or `transform.script` (Lua, global `event`, `return event`). A failed transform discards the event.

## Filters (`dependencies[].filters`)

| Kind | Field | Matches on |
|---|---|---|
| Expression | `exprs[]` (`expr`, `fields[]` with `name` and `path`) | data; govaluate syntax |
| Data | `data[]` (`path`, `type`, `value[]`, `comparator`, `template`) | data; gjson path |
| Context | `context` (`type`, `subject`, `source`, `datacontenttype`) | exact match |
| Time | `time` (`start`, `stop` as `HH:MM:SS`, `timezone`) | event time; start inclusive, stop exclusive; may wrap midnight; UTC default |
| Script | `script` | Lua returning true or false, global `event` is the data |

- Combine kinds with `filtersLogicalOperator`, entries with `dataLogicalOperator` / `exprLogicalOperator`: `and` (default) or `or`, lower case.
- Data `type`: `string`, `number`, `bool`. String values are **unanchored regular expressions**; only `=` (default) and `!=` apply. Numbers support `>= > = != < <=`.
- Several `value` entries are ORed. So `!=` with two or more values is true for almost anything; use one regex `^(a|b)$`.
- A missing path or filter error discards the event (logged as a warning).

## Parameterization

Three places, different `dest` roots:

| Where | `dest` is relative to |
|---|---|
| `triggers[].parameters` | the trigger `template` (for example `http.url`, `argoWorkflow.args.1`) |
| `template.k8s.parameters`, `template.argoWorkflow.parameters` | the resource object (`spec.arguments.parameters.0.value`) |
| `http.payload`, `awsLambda.payload`, `kafka.payload`, ... | a new JSON request body |

`src`: `dependencyName` plus one of `dataKey`, `dataTemplate`, `contextKey`, `contextTemplate` (templates use `.Input` and sprig). `value` is the fallback. No selector and no `value` injects the whole event. A selector that resolves to nothing with no `value` fails the trigger; a dependency absent because of `||` is skipped. `useRawData: true` keeps the JSON type (number, bool, object). `operation`: `overwrite` (default), `append`, `prepend`.

## Trigger types (`template.<key>`)

| Key | Action | Note |
|---|---|---|
| `argoWorkflow` | Workflow operations via `argo` CLI | `submit` (default), `submit-from`, `resubmit`, `retry`, `resume`, `suspend`, `terminate`, `stop` |
| `k8s` | any object | `create` (default), `update`, `patch`, `delete`; `update`/`patch` create if absent; `patchStrategy` defaults to merge patch; `liveObject` |
| `http` | HTTP request | `payload`, `headers`, `secureHeaders`, `basicAuth`, `tls`, `timeout` (seconds) |
| `awsLambda` | invoke | `functionName`, `region`, `payload`, `invocationType`, `roleARN` |
| `kafka`, `nats`, `pulsar` | publish | `payload` |
| `azureEventHubs`, `azureServiceBus` | publish | |
| `slack` | message | `slackToken`, `channel`, `message`, threading |
| `email` | SMTP | `host`, `port`, `to` |
| `openWhisk` | invoke action | |
| `log` | write the event to Sensor logs | debugging only; `intervalSeconds` |
| `custom` | your gRPC server | `serverURL`, `spec`; see `docs/sensors/triggers/build-your-own-trigger.md` |

`k8s` and `argoWorkflow` take `source`: `resource` (inline), `inline`, `file`, `url`, `configmap`, `git`, `s3`. Remote sources are fetched at trigger time and become a runtime dependency and trust boundary.

`rateLimit: {unit: Second|Minute|Hour, requestsPerUnit: N}` delays, it does not drop. `policy.status.allow: [200, 202]` applies to HTTP and Lambda.

`spec.errorOnFailedRound` is accepted, but no runtime code on `master` reads it. Do not rely on it.
