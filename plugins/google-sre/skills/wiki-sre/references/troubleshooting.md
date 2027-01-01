# Troubleshooting

A learnable loop: observe, hypothesise, test, repeat, combining general method with knowledge of the system.

## Key ideas
- Loop: problem report, triage, examine, diagnose, test and treat, cure. It is the hypothetico-deductive method.
- Triage comes first: judge severity and stabilise the system as far as possible before hunting causes. See [emergency response](emergency-response.md).
- Knowing how the system should behave is what makes hypotheses good.

## How to apply
1. **Report:** record expected behaviour, actual behaviour and how to reproduce, in a ticket rather than a private message.
2. **Examine:** metrics first to find when and where it started, then logs and request traces. Useful aids are adjustable or sampled log verbosity, endpoints that expose current config and recent calls, and a shared request ID across components.
3. **Diagnose:**
   - Divide the stack: walk it end to end, or bisect a large one; inject known input at each boundary.
   - Ask what it is doing, why, and where time or output goes.
   - Ask what touched it last. Line up deploys, config pushes and traffic-mix changes against graphs.
4. **Test:** order by likelihood and risk; prefer tests that rule whole groups in or out. Watch for confounders (a probe from your laptop takes a different path from the server) and side effects (debug logging can worsen latency). Make changes methodically and write them down, so you can restore the system.
5. **Cure:** confirm the factors, fix, record. Often there are several contributing factors and reproduction in production is not possible; say "probable" when it is.

A convenient working note per hypothesis (our layout, not from the sources): claim, test, predicted result, actual result, verdict.

## Negative results
A ruled-out idea is real information. Write it down and share it, so nobody repeats the work; postmortems, documented anti-patterns and benchmarks all count.

## Pitfalls
- Chasing irrelevant or misread metrics.
- Not knowing how to probe the system safely.
- Exotic theories, or assuming the last incident is repeating. Common causes are more likely.
- Treating correlation as cause. With many metrics, coincidences are certain. In the book's App Engine case a plausible indexing theory collapsed once unrelated static requests were seen to be slow too; the real cause was thousands of access-control objects created by a security scan.
- Refusing to mitigate without a diagnosis. In that same case, giving the app larger instances bought time to launch.

## Make the next one easier
Build in white-box metrics, structured logs and clear interfaces; record every change at every layer; simplify.

## Since publication (not from the sources)
OpenTelemetry is the common way to get the request correlation and tracing described here. On Kubernetes, events, recent ReplicaSets and Git history answer "what changed" quickly. The workspace `root-cause-debugging` skill covers code-level debugging.

## Related
[incident management](incident-management.md), [monitoring](monitoring.md), [emergency response](emergency-response.md), [postmortems](postmortems.md), [simplicity](simplicity.md)

## Sources
- https://sre.google/sre-book/effective-troubleshooting/
- https://sre.google/workbook/on-call/

_Created using Anthropic Claude._
