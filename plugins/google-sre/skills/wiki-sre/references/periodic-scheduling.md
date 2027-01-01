# Distributed periodic scheduling (cron)

Making cron reliable means replicating a small piece of state and never being unsure whether a job was launched.

## Key ideas
- Single-host cron has one failure domain and keeps no record of launches.
- Jobs differ: garbage collection can run twice or skip a turn; a mass email must not go twice and a monthly payroll run must not be missed.
- A scheduler cannot know which kind it has, so lean towards skipping: a missed run is usually easier to repair than a doubled one.
- Scheduling on a cluster adds isolation, resource requests and partial launch failure: some calls succeed and the sender dies.

## Design pattern
- Run a few replicas of the scheduler under consensus ([distributed-state](distributed-state.md)); only the leader launches.
- The leader records "about to launch" to a quorum before acting, and "launch finished" after. Followers then hold the same schedule and know which launches are open.
- Identify each launch by job name and scheduled time.
- A new leader must resolve open launches. That needs either idempotent operations, or the ability to look up whether each happened. Precomputing downstream job names that include the scheduled time gives the lookup; without the time, a finished run can be mistaken for "never launched" or a new one confused with an old one.
- A deposed leader must stop calling the scheduler at once.
- Keep failover under a minute, the smallest schedule interval, using hot spares.
- Keep dependencies few. State is small: keep the log and snapshots on local disk, copy snapshots to shared storage, and accept losing the newest log entries only if every replica is lost together. Compact the log with snapshots. New replicas fetch state from peers.
- Running within one datacenter gives low latency and shared fate with its core dependency, the cluster scheduler; still place replicas in separate power domains.

## Thundering herd
Teams set "daily" to midnight and large jobs collide. Let users leave a field unspecified so the system picks a value by hashing the job configuration, spreading launches. Spikes from real time dependencies remain.

## How to apply (reviewing a scheduled job)
| Question | If the answer is bad |
| --- | --- |
| Safe to run twice? | Add an idempotency key or a lock with a fenced write |
| Safe to skip? | Add catch-up logic and alert on a missed run |
| What if it overruns its interval? | Forbid overlap or make runs partition their work |
| Who notices failure? | Alert on time since last success, or on the job's effect |
| Does it start on the hour with others? | Add jitter or hash-based offsets |
| Does it have resource requests and a deadline? | Set both |

## Watch out for
- A record that a launch was attempted is not proof the job succeeded; owners must monitor outcomes.
- Failover can be slow enough that a launched job has already finished; a lookup must still tie it to its scheduled time.

## Since publication (not from the sources)
- Kubernetes CronJob covers much of this but documents that a job may occasionally be created twice or not at all, so jobs should be idempotent. Relevant fields: concurrencyPolicy, startingDeadlineSeconds, activeDeadlineSeconds, backoffLimit and timeZone. Too many missed schedules can stop a CronJob from being scheduled; check the current documentation.

## Related
[distributed-state](distributed-state.md), [data-pipelines](data-pipelines.md), [automation](automation.md), [monitoring](monitoring.md), [cascading-failures](cascading-failures.md)

## Sources
- https://sre.google/sre-book/distributed-periodic-scheduling/

_Created using Anthropic Claude._
