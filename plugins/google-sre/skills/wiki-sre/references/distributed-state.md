# Distributed state and consensus

Whenever processes must agree (leader, lock, membership, commit, config), use a proven consensus system rather than heartbeats and timeouts.

## Key ideas
- Partitions will happen, so under a partition you give up either availability or a consistent view (CAP).
- Homegrown schemes fail: timeout-based "shoot the other node" can leave both or neither active; gossip-elected leaders split brain; manual promotion is safe but slow and arrives exactly when responders are busiest.
- Eventual consistency pushes hard, error-prone work onto application developers; clock skew makes "last write wins" risky.
- Consensus (Paxos, Raft, Zab) needs a majority. It is always safe; it makes progress only while enough replicas can talk, helped by randomised backoff.
- Build on a service (etcd, ZooKeeper, Consul) or a higher-level store, not on the raw algorithm.

## Uses
Replicated state machines give datastores and config stores; leader election gives highly available single-writer services; locks and barriers coordinate workers (use expiring, renewable leases); queues should hand out leases, not delete on claim.

## Sizing and placement
| Replicas | Failures tolerated | Note |
| --- | --- | --- |
| 3 | 1 | No margin during maintenance |
| 5 | 2 | Usual choice where unavailability is unacceptable; replace members when down to 3 |
| 6 | 2 | Can be worse than 5 if the extra one shares a site |

- Tolerating f failures needs 2f+1 replicas (3f+1 for Byzantine faults).
- Spread across failure domains, but not wider than your clients' own: if the clients die with the region, extra distance buys only latency.
- Losing quorum for good means forced reconfiguration with possible data loss. Keep separate snapshots: software bugs and operator error cross every replica.

## Performance
- Cost is round trips plus durable log writes. Indicative: about 1 ms RTT within a datacenter, 45 ms across the US, 70 ms New York to London; a 10 ms disk write caps one sequential stream near 100 operations/s, even with negligible network delay.
- A stable leader saves a round trip but concentrates load and bandwidth, and penalises distant clients.
- Batching and pipelining raise throughput; a combined log reduces disk seeks.
- Reads: any replica (may be stale), leader, quorum read, or quorum leases (fast local reads, slower writes).
- Shard to scale writes; adding replicas helps reads but costs writes.
- With many remote clients, put regional proxies in front.

## Placement traps
- Leaders gathering in one site (latency-seeking, faster machines, older processes) create a hidden bandwidth and failover hazard.
- One "linchpin" replica shared by both fast quorums: losing it raises latency sharply. Hierarchical quorums (for example 3 groups of 3) soften this.
- Spikes routed to the nearest replica can cascade to the next.

## Monitor
Members healthy and lagging; a leader exists; leader changes and term numbers; transaction number advancing; proposals versus commits; latency distributions, network RTT and log sync time.

## Since publication (not from the sources)
- etcd and most current stores use Raft. In Kubernetes, etcd disk sync latency and database size are common causes of control-plane trouble, and Lease objects provide leader election.
- A lease holder can pause and act after expiry; protect the resource with a fencing token or version check.

## Related
[periodic-scheduling](periodic-scheduling.md), [data-integrity](data-integrity.md), [data-pipelines](data-pipelines.md), [configuration](configuration.md), [cascading-failures](cascading-failures.md), [non-abstract-design](non-abstract-design.md)

## Sources
- https://sre.google/sre-book/managing-critical-state/

_Created using Anthropic Claude._
