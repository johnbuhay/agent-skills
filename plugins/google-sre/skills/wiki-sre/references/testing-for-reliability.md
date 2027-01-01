# Testing for reliability
Testing reduces uncertainty about how a change will behave; the more reliability you need, the more you need to test.

## Key ideas
- Past monitoring predicts the future only while the system is unchanged; tests cover what a change alters. A passing test does not prove reliability, whereas failing tests generally show it is missing.
- A defect blocked before release costs users nothing and has no repair time in production.
- Better coverage permits faster change before reliability drops below target.

## Layers
| Kind | Question |
|---|---|
| Unit | does one piece behave as specified? |
| Integration | do assembled components work together? |
| Smoke | do the few critical behaviours work at all? |
| Performance | has speed or resource use crept up? |
| Regression | has an old bug returned? |
| Configuration (in production) | does running state match what is checked in? |
| Stress | where is the limit and how does it fail? |
| Canary | does real traffic expose something new? |
| Probe | do known requests behave correctly, now? |

## How to apply
- Starting from little coverage, take the highest value first: smoke tests per release, then business-critical code and APIs other teams use. Turn each reported bug into a failing test before fixing it.
- Keep continuous build and test; fix a broken mainline before other work. A predictable build is what makes urgent releases fast.
- Set explicit coverage goals in proportion to criticality.
- Test configuration as carefully as code, with deadlines on loading. A checked schema and a bounded parser beat executable configuration.
- Test operational tools, especially those that bypass normal APIs. Gate risky tools so they can only touch replicas taken out of service, and check service behaviour is unchanged around automation runs.
- Design recovery tools to work offline on checkpoints so they can be tested routinely; online repair races against live, eventually consistent behaviour.
- Replay known-good and known-bad requests as release tests and, where safe, as production probes. Roll probes and application together so old and new combinations are exercised; include probes in readiness so a bad version receives no traffic.
- For random or chaos testing, log the seed and actions; replay shows how often the fault recurs.

## Fault order
Comparing how errors grow with exposure hints at the fault type: growth proportional to traffic means plainly broken code (turn odd requests into regression tests); faster growth suggests corrupted state affecting later requests, which is much harder and worth catching during rollout.

## Watch out for
- Flaky tests: with tens of thousands per change, each must be extraordinarily reliable or good changes get rejected routinely.
- Slow feedback: results after the author has switched context are far less useful.
- Production is deliberately mixed-version during rollouts, so tests must be clear about which binary and configuration they target.
- Break-glass that silently skips tests; keep them running and record the result.
- Configuration in a separate tree that test automation ignores.

## Since publication (not from the sources)
Contract testing, policy-as-code checks on manifests, and managed fault injection (for example AWS Fault Injection Service or Chaos Mesh) are now common ways to cover these layers.

## Related
[release engineering](release-engineering.md), [canarying](canarying.md), [configuration](configuration.md), [cascading failures](cascading-failures.md), [handling overload](handling-overload.md), [data integrity](data-integrity.md), [monitoring](monitoring.md), [emergency response](emergency-response.md)

## Sources
- https://sre.google/sre-book/testing-reliability/

_Created using Anthropic Claude._
