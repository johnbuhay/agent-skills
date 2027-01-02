# Load balancing

Spread requests in layers (between sites, then between tasks) so that no location or task is the limit while others sit idle.

## Key ideas
- "Optimal" depends on the traffic: latency-sensitive requests go to the nearest site with room; bulk transfers may take an emptier, farther path.
- Inside a datacenter, a service can only take traffic until its busiest task is full. Poor spread is wasted, reserved capacity.
- Balancing, [shedding](handling-overload.md) and autoscaling act on the same load and must be designed together (see [managing-load](managing-load.md)).

## Global and frontend layer
| Technique | Strength | Limit |
| --- | --- | --- |
| DNS | Acts before any connection | Resolvers hide the user's location, cache past your control; clients choose among addresses with no weighting; replies hold few addresses |
| Anycast VIP | One address, nearest site by BGP, long DNS TTLs possible | Nearby demand can swamp a site; route flaps can reset connections |
| Packet-level balancer behind a VIP | Hides the backend pool | Needs consistent mapping of packets to backends |
| L7 proxy at the edge | Terminates TLS near the user, buffers slow clients, routes by path, retries, health-checks | It is itself a capacity to plan and load test |

- Use consistent hashing plus connection tracking. A plain hash modulo N remaps almost every connection when one backend leaves.
- Encapsulating packets (rather than rewriting MAC addresses) frees balancers and backends from one L2 domain; watch MTU.

Sources differ: the 2016 book treats DNS balancing as the simple, effective first layer; the 2018 workbook's Google Cloud balancer drops DNS balancing for stabilised anycast because clients do not honour TTLs. Prefer the later where anycast is available.

## Inside a datacenter

### Taking bad tasks out
- A per-backend cap on outstanding requests is a crude safety net only.
- Give backends a "lame duck" state: still serving, asking clients to send new work elsewhere. On SIGTERM: enter it, finish in-flight work, then exit. A drain window of roughly 10 to 150 s suits most services.
- Stay lame duck while warming up, so caches and JITs settle before full traffic.

### Subsetting
Each client connects to a subset of backends (typically 20 to 100) to bound connection overhead. Random subsets balance badly unless very large. Deterministic subsetting groups clients into rounds, shuffles the backend list once per round with that round's seed, and hands each client in the round a different slice. Result: near-equal connections per backend, and a failed backend's load spreads widely.

### Picking a backend
| Policy | Behaviour |
| --- | --- |
| Round robin | Up to 2x CPU spread: uneven clients, query costs that differ by 1000x, mixed hardware, noisy neighbours, restarts |
| Least-loaded (fewest active requests) | Sees only this client's requests; performs about as badly at scale |
| Weighted round robin | Weights from backend-reported success rate, error rate and utilisation; much tighter spread |

A task failing fast can look idle and attract all the traffic (a sinkhole). Count recent errors as load.

## Watch out for
- Utilisation-based balancing reads cheap rejections as efficiency and sends more traffic to the failing site.
- Measure demand at or near the client; connections refused at a proxy may never appear in backend metrics.
- Cap expensive requests in the API (for example, pagination) rather than asking the balancer to absorb them.

## Since publication (not from the sources)
- Envoy and Istio offer consistent-hash and least-request (power of two choices) balancing and outlier detection, which cover several points above; verify the defaults in your version.
- On Kubernetes, L4 balancing of long-lived HTTP/2 or gRPC connections pins traffic to few pods; balance at L7.

## Related
[handling-overload](handling-overload.md), [managing-load](managing-load.md), [cascading-failures](cascading-failures.md), [monitoring](monitoring.md), [non-abstract-design](non-abstract-design.md)

## Sources
- https://sre.google/sre-book/load-balancing-frontend/
- https://sre.google/sre-book/load-balancing-datacenter/
- https://sre.google/workbook/managing-load/

_Created using Anthropic Claude._
