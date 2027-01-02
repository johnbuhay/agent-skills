# Migration review scorecard

Score each check at five points for demonstrated success and zero for
demonstrated failure. Mark missing evidence unknown and withhold the total
until all 20 checks have evidence. Cite a command, fixture or file for each.
Automated results cover observable behavior. The reviewer checks semantic
accuracy, scope and preserved knowledge.

| Area | Five points per check |
|---|---|
| Correctness (25) | Valid metadata, valid commands, supported runtime, accurate examples, correct outcomes |
| Preservation (15) | Every source mapped, omissions justified, attribution retained |
| Portability (15) | Clean install, independent dependency resolution, no local assumptions |
| Routing (10) | Explicit invocation works, implicit and unrelated prompts route correctly |
| Context (10) | Focused entry point, task-specific reference selection |
| Permissions (10) | Least privilege, read-only review verified |
| Behavior (10) | Positive fixture succeeds, faulty fixture fails |
| Maintenance (5) | Repeat import and rebuild produce no changes |

Target 90/100. Block release for unresolved high-impact defects, unsafe
side effects, unexplained omissions, missing dependencies, failed fixtures
or drift regardless of total. Use migration-doctor, audit-skill, check-migration
and check-all for structural gates. Record authenticated routing as a separate
gate. Never infer model behavior from installation or simulated traces.
