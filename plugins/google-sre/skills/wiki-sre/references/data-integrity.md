# Data integrity

The goal is that users can get correct data when they expect it; what matters is a proven restore, not a backup.

## Key ideas
- To users, lost, corrupted and long-unavailable data look the same.
- Integrity needs stricter targets than uptime: 99.99% good bytes of a 2 GB file still allows about 200 KB of garbage.
- Replication is not recoverability; it copies deletes and corruption everywhere.
- Backups can be loaded back into the application in useful time; archives serve audit and compliance and may be slow to retrieve (a week in the book's example).
- Set SLOs for data availability per failure mode, then practise meeting them. See [slo](slo.md).

## Failure space
Combine cause (user, operator, application bug, infrastructure, hardware, site loss), scope (wide or narrow) and rate (sudden or creeping): 24 cases. The commonest user-visible losses come from software bugs deleting data or breaking references; the hardest are low-grade and found weeks or months later.

## Defence in depth
| Layer | Guards against | Practice |
| --- | --- | --- |
| Soft delete | User and developer error | Trash folder; mark, then destroy after 15 to 60 days; storage-level lazy deletion where privacy rules allow; APIs that are hard to bypass |
| Backups and recovery | Everything soft delete misses | Tiers, below |
| Early detection | Silent corruption | Out-of-band validators |
| Replication (supporting) | Media and site loss, including of backups | Widely used redundancy schemes |

### Backup tiers
1. Frequent local snapshots, kept hours to a few days, restore in minutes.
2. Copies in a different storage technology at the same site, kept days to weeks, restore in hours.
3. Offline or offsite, less frequent, kept longer, for site loss or a low-level storage bug.

Many services keep 30 to 90 days. Decide recovery point, recovery time and reach-back first; they dictate method, frequency, location and retention. Diversity matters: a flaw in one layer can take every copy that depends on it.

### At scale
Verify and freeze settled data ("trust points"), then copy only changes; shard so copy, check and restore run in parallel. Long incremental chains are themselves a risk.

### Validation
Check only invariants whose breach would hurt users; too strict gets switched off, too loose misses damage. Run the disastrous checks daily, fuller ones less often. Rate-limit them, keep audit logs and playbooks. A shared framework with product-owned rules works well.

### Prove recovery
Automate end-to-end restores continuously and alert when they stop succeeding. Check completeness, resources, duration, progress visibility and dependence on things you cannot reach at night.

## Cases
- A mail service restored lost data from tape within hours of its estimate because the restore had been rehearsed.
- A music service's refactored deletion pipeline raced its own stages and removed about 600k audio references; a user report found it a month later. About 436k were restored from offsite tape in roughly a week; the rest came from store copies and client re-uploads. Lessons: stages reading copies of different ages will race, and alert on abnormal global deletion rates.

## Watch out for
- Uncoordinated backups across several stores restore into inconsistent references.
- Old backups may not load after schema changes.
- A service gaining user-written data needs its plan redone.

## Since publication (not from the sources)
- Immutable or object-locked backups in a separate account address ransomware and compromised credentials.
- For EKS, cover etcd-backed objects (or rebuild them from Git), persistent volumes and external stores separately.

## Related
[data-pipelines](data-pipelines.md), [distributed-state](distributed-state.md), [emergency-response](emergency-response.md), [testing-for-reliability](testing-for-reliability.md), [risk-and-availability](risk-and-availability.md)

## Sources
- https://sre.google/sre-book/data-integrity/

_Created using Anthropic Claude._
