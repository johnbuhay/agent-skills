# Managing load (balancing, autoscaling, shedding together)

Load balancing, autoscaling and load shedding all steady the same load, so configure and monitor them as one system.

## Key ideas
- Failures often come from tools that are each correct alone but feed each other.
- No amount of shedding, scaling or throttling helps when every part fails at once; plan the manual controls beforehand.

## A global serving path (the pattern)
Anycast address, packet balancer (consistent hashing and connection tracking), edge proxy that terminates TLS and routes, then a global controller that picks the nearest backend with free capacity. Health-failing backends are drained; canaries limit bad releases. See [load-balancing](load-balancing.md).

## Autoscaling rules
| Risk | Control |
| --- | --- |
| Unhealthy or starting instances dilute the average, so no scale-up | Scale on capacity as the balancer sees it; ignore instances until ready; auto-heal with enough start-up grace |
| Scale-down too eager | Scale up fast, down slowly; a failed scale-up is the dangerous direction |
| New instances arrive slowly | Keep the target well clear of the bottleneck; hold spare for spikes and failover |
| Bug or stuck dependency burns CPU and scales forever | Set minimum and maximum, with quota to reach the maximum |
| Automation misbehaving | An obvious, fast, documented kill switch and manual scaling |
| Backends flattened by a bigger frontend | Analyse dependencies and shared quota before enabling |
| Sticky or stateful sessions | Adding instances does not move hot users; use consistent hashing; vertical scaling only with care |
| Zone or region imbalance | Rebalance and set per-location floors |

## Interactions to design for
- Scaling should start before shedding does; otherwise you drop traffic you could have served.
- The balancer must know which responses were errors. In the workbook example, shedding made requests look cheap in one region, so the balancer sent it even more while two regions sat idle. Counting a rejection as more than 100% utilisation fixes it.
- Routing to the nearest site plus autoscaling can gather all capacity in one place; losing it then overloads the rest.
- Deadlines bound how long requests hold resources; without them, both shedding and autoscaling react to work nobody wants.
- Monitor for feedback loops and be able to switch the controls off together.

## Case: a launch far beyond forecast
Load testing covered 5x the estimate; real traffic was about 50x. A packet-level balancer in front of self-run proxies left TLS, slow clients and attack traffic on the proxies. After moving to a global L7 balancer, demand proved higher still. Slow backends and balancer retries halved the shared proxies' worldwide capacity; client retries (one immediate, then constant backoff), synchronised by bursts of quick errors, spiked to 20x the previous peak. Fixes: isolate that service's proxy pool, enlarge it, cap accepted traffic, and add jittered truncated exponential backoff in clients. Lessons: measure demand near the client, and load test the proxy tier against slow backends.

## Watch out for
- Refused connections may be invisible to request monitoring.
- One service scaling into a shared quota can starve its neighbours.
- Separate teams owning each control makes nobody own the combination.

## Since publication (not from the sources)
- For EKS the same controls map to HPA or KEDA, node provisioning (Karpenter or Cluster Autoscaler) and mesh or proxy limits. Node start-up time adds to reaction time, and PodDisruptionBudgets limit how fast capacity can be removed on purpose.

## Related
[load-balancing](load-balancing.md), [handling-overload](handling-overload.md), [cascading-failures](cascading-failures.md), [launches](launches.md), [automation](automation.md), [monitoring](monitoring.md), [canarying](canarying.md)

## Sources
- https://sre.google/workbook/managing-load/

_Created using Anthropic Claude._
