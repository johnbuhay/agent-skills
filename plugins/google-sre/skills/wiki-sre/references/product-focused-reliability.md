# Product-focused reliability
Make SRE answerable for what users are trying to do, not only for the services behind it.

## Key ideas
- Service SLOs approximate user need. They miss client faults and asynchronous flows, page on things users never see, and grow faster than teams can cover.
- Model the product as user objectives broken into steps, each with start, success and failure conditions and the calls behind it. Ideally product management owns this model (critical user journeys or jobs to be done).
- Rank by business impact, using the same indicators and severity rules used for incidents.

## How to apply
1. Stakeholders: product, UX, engineering, support; record who is responsible for what.
2. Product model: a registry of objectives and steps.
3. Severity and criticality: for example critical (hard dependency of a core objective), important (degrades gracefully or auxiliary), none.
4. Measure: attach each SLO to a step, then ask how many failures or how much delay users tolerate for that step.
5. Onboard one objective with a few steps, then iterate. Offboard what no longer matters.

| SLO type | Cost | Coverage | Confidence | Delay |
|---|---|---|---|---|
| Service (server, LB, probe) | low | narrow: what the service sees | high | seconds to minutes |
| Client-side | moderate | broad, real experience | lower: lost data, device and network noise | about 15-60 min |
| End-to-end (joined sources) | very high, months | one feature | high | hours to daily |

Spend the expensive kinds on the few critical steps.

## Request annotation
Tag requests with the objective and step so dashboards, incident severity, SLO filtering and load shedding can use it. Client-side tagging is accurate but needs UI teams; server-side inference is cheaper and rougher. Propagate the tag through the stack.

## Ongoing balance
Invest in all three: better measurement of covered steps, covering more steps, and fixing what the measurements show.

## Fit
Needs clear ownership beyond engineering, a maintained product model, services that development teams can run with shared standards (platform-provided baseline support), and a visible link to users. Low-level infrastructure can treat client teams as users, pass through their clients' step tags, or stay service-oriented.

## Watch out for
- A model SRE builds alone goes stale.
- One instrumentation method applied everywhere costs more than it returns.
- Every SLO has a carrying cost.
- Product focus does not remove the need to keep servers healthy; baseline standards cover that.

## Related
[sli](sli.md), [slo](slo.md), [engagement-model](engagement-model.md), [handling-overload](handling-overload.md)

## Sources
- https://sre.google/resources/practices-and-processes/product-focused-reliability-for-sre/

_Created using Anthropic Claude._
