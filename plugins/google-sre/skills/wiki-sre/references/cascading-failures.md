# Cascading failures

A failure that grows by positive feedback: losing some capacity raises load on the rest until they fail too.

## Key ideas
- Overload is the usual cause. A full site fails, its traffic lands elsewhere, and useful throughput there drops below what it handled before.
- Recovery needs load far below the trigger point. A service healthy at 10k requests/s that collapsed at 11k may need to drop to about 1k if only a tenth of tasks are healthy.
- Resource exhaustion chains: slow CPU raises in-flight requests, which eats memory, which shrinks caches, which hits backends. Symptoms rarely point at the cause.
- Changes that help the steady state (retries, failover, killing unhealthy tasks, caches) can all deepen a large failure.

## Triggers
Task deaths or a "query of death"; rollouts and config pushes; organic growth; drains and maintenance; a shift in request mix or cost; vanishing slack CPU that was being relied on.

## Design against it
| Area | Practice |
| --- | --- |
| Capacity | Load test to the breaking point; provision N+2 (5k requests/s per cluster and a 19k peak needs six) |
| Queues | For steady traffic keep the queue at most about half the thread pool; a queue 10x the pool turns 100 ms into 1.1 s |
| Shedding | Fail early and cheaply; consider LIFO or CoDel to discard stale work |
| Retries | Randomised exponential backoff, capped per request and per process, one layer only; 4 attempts at 3 layers is 64 hits on the database |
| Errors | Distinguish retriable, permanent and overloaded |
| Deadlines | Always set; propagate the remaining time and cancellation downstream; check it before each stage |
| Bimodal latency | Fail fast on unreachable dependencies and limit per-key or per-client in-flight share; watch distributions, not means |
| Cold caches | Know whether a cache is for latency or for capacity; ramp traffic into cold sites |
| Call graph | No request-path calls between peers in one layer (deadlock, amplification) |
| Health checks | Separate "process alive" (scheduler) from "can serve" (balancer) |

Example of the bimodal trap: 1,000 threads, 100 ms requests, 1,000 requests/s; if 5% hang until a 100 s deadline they want 5,000 threads and about 80% of all requests fail.

## Testing
Load each component until it breaks and beyond, with both ramps and steps. Check that it keeps its peak useful throughput, exits degraded mode unaided, and recovers after load falls. Test what big clients do on errors, and what happens when a non-critical backend is blackholed rather than down.

## Responding (during an incident)
Run it under [incident-management](incident-management.md). Options, each with cost:
1. Add capacity (may not be enough in a death spiral).
2. Temporarily stop health-check kills that keep removing tasks.
3. Restart wedged tasks, canaried and slowly; a cold cache can make this worse.
4. Address the trigger, drop load hard (even to about 1%), let tasks become healthy, ramp up.
5. Switch to degraded mode; stop batch work; block the harmful queries.

Check recent changes early and consider rollback.

## Watch out for
- Capacity planning lowers the odds but does not protect you after losing a large part of the fleet.
- Restarting before the cause is understood may only move the load.

The book's example ends by enabling autoscaling; the later workbook warns that autoscaling can amplify a cascade (failing dependency, stuck requests, more instances). Prefer the later: bound it ([managing-load](managing-load.md)).

## Since publication (not from the sources)
- In Kubernetes, a liveness probe that checks dependencies, or that times out under CPU load, produces the restart spiral above; keep liveness trivial and put serving ability in readiness.
- "Metastable failure" is the name now common for a state that persists after the trigger is removed.

## Related
[handling-overload](handling-overload.md), [load-balancing](load-balancing.md), [managing-load](managing-load.md), [emergency-response](emergency-response.md), [testing-for-reliability](testing-for-reliability.md), [canarying](canarying.md)

## Sources
- https://sre.google/sre-book/addressing-cascading-failures/
- https://sre.google/workbook/managing-load/

_Created using Anthropic Claude._
