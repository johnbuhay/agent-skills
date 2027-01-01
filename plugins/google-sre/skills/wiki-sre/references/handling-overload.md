# Handling overload

Every service will be offered more than it can do; decide in advance what it degrades, rejects and retries.

## Key ideas
- Order of preference: redirect elsewhere, serve a cheaper degraded answer (smaller search set, stale local copy), then reject cleanly.
- A protected task keeps serving its provisioned rate at normal latency under 2x to 10x excess and does not crash. It should not shut itself off under load.
- Requests per second is a poor capacity unit because request cost varies and drifts. Budget in resources, usually CPU time (garbage collection turns memory pressure into CPU); track other resources separately when over-provisioning them is too costly.

## Protection in layers
| Layer | Mechanism |
| --- | --- |
| Global | Per-customer quotas in CPU-seconds, aggregated in near real time; may oversubscribe, since not everyone peaks at once |
| Client | Adaptive throttling: reject locally when the backend is refusing |
| Task | Shed by local utilisation: CPU, runnable-thread load average (smoothed), memory |
| Retry | Budgets per request, per client, and one retrying layer only |

### Criticality
Tag every request with one of four levels, set near the user and propagated down the whole call tree.
| Level | Meaning |
| --- | --- |
| CRITICAL_PLUS | Failure has serious user impact |
| CRITICAL | Default for production; provision for this and above |
| SHEDDABLE_PLUS | Partial unavailability expected; default for batch |
| SHEDDABLE | Frequent loss acceptable |

Shed lowest first, and keep quota and throttling statistics per level. Criticality is separate from latency needs: type-ahead suggestions are urgent and sheddable.

### Client-side throttling
Rejecting still costs something, and a flood of rejections can itself overload a backend. Each client tracks, over about two minutes, requests attempted and requests accepted. Once attempts exceed K x accepts, it drops a growing fraction locally. K = 2 is the usual choice: it wastes some backend work but recovers quickly. A lower K (such as 1.1) is stricter. It works poorly for clients that call rarely.

### Retries
- At most 3 attempts per request.
- Retry only while retries are under about 10% of a client's requests; this holds amplification near 1.1x instead of 3x.
- Carry the attempt count; a backend that sees many retries answers "overloaded, do not retry".
- Retry only at the layer directly above the rejection. Higher layers get an error or a degraded response.
- A few hot tasks: retry. Most of the cluster hot: do not.
- Timing differs by chapter: with only a few hot tasks, this one retries at once (it will probably land elsewhere), while the [cascading-failures](cascading-failures.md) chapter says to always use randomised exponential backoff.

## Connections are load too
Idle health checks from very many clients can cost more than the work, and mass connects from batch jobs can topple backends. Balance on utilisation rather than request count, tune or drop idle connections, and put batch clients behind their own proxy tier so it takes the hit.

## Watch out for
- Shedding that returns fast errors can attract more traffic from the balancer ([managing-load](managing-load.md)).
- Degraded paths that never run rot; exercise them, and alert when many tasks are in them.
- Keep shedding logic simple and give it an off switch.

## Since publication (not from the sources)
- The throttling equation was not in the downloaded text. From memory, the client's rejection probability is max(0, (requests - K x accepts) / (requests + 1)). Verify against the chapter.
- Kubernetes API Priority and Fairness and Envoy local rate limiting, circuit breakers and retry budgets are ready-made building blocks.

## Related
[load-balancing](load-balancing.md), [cascading-failures](cascading-failures.md), [managing-load](managing-load.md), [monitoring](monitoring.md), [risk-and-availability](risk-and-availability.md), [testing-for-reliability](testing-for-reliability.md)

## Sources
- https://sre.google/sre-book/handling-overload/
- https://sre.google/sre-book/addressing-cascading-failures/

_Created using Anthropic Claude._
