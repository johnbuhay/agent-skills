# SRE wiki index

## Objectives

- [sre-fundamentals](references/sre-fundamentals.md): SRE treats operations as a software problem, run by engineers against agreed reliability targets.
- [risk-and-availability](references/risk-and-availability.md): Reliability is a level of risk chosen on cost and user need, then designed for with simple arithmetic.
- [sli](references/sli.md): An SLI is a measure of how good users find a service, best expressed as good events divided by valid events.
- [slo](references/slo.md): A target for an SLI over a time window, set at the level where a typical user stays content, and used to decide what to work on.
- [error-budgets](references/error-budgets.md): The unreliability an SLO permits (100% minus the target), treated as something to spend.
- [error-budget-policy](references/error-budget-policy.md): The agreed, written answer to what changes, and who changes it, when the budget is nearly or fully spent.
- [alerting-on-slos](references/alerting-on-slos.md): Page or ticket on how fast the error budget is burning, checked over a long and a short window.
- [monitoring](references/monitoring.md): Collecting and using data about a system to alert, diagnose, display, plan and compare changes.
- [product-focused-reliability](references/product-focused-reliability.md): Make SRE answerable for what users are trying to do, not only for the services behind it.
- [slo-workshop](references/slo-workshop.md): A facilitated session where a mixed group derives SLIs and SLOs from user journeys, followed by the work of making them stick.

## Incidents

- [on-call](references/on-call.md): Being reachable to respond to production problems within an agreed time, organised so it stays sustainable.
- [incident-management](references/incident-management.md): A pre-agreed structure for coordinating, communicating and keeping control while people fix an urgent problem.
- [emergency-response](references/emergency-response.md): What to do when things are badly broken: limit the harm first, get help, use paths you have already tested.
- [troubleshooting](references/troubleshooting.md): A learnable loop: observe, hypothesise, test, repeat, combining general method with knowledge of the system.
- [postmortems](references/postmortems.md): A blameless written account of an incident, its impact, causes and follow-up, used to change the system.
- [outage-tracking](references/outage-tracking.md): Recording every alert and grouping them into incidents, so patterns too small or too spread out for a postmortem become visible.

## Operations

- [toil](references/toil.md): Recurring operational work that leaves the service no better than before and grows as the service grows.
- [automation](references/automation.md): Software that does operational work; best of all is a system designed so the work never arises.
- [simplicity](references/simplicity.md): Simple systems fail less, are fixed faster and are easier to test, so SREs defend simplicity end to end.
- [operational-overload](references/operational-overload.md): A team is overloaded when urgent work keeps displacing its priorities; left alone it does not correct itself.
- [interrupts](references/interrupts.md): Unplanned or time-sensitive operational work, managed by how the team is organised rather than by individual willpower.

## System design

- [non-abstract-design](references/non-abstract-design.md): Design a system by iterating from a whiteboard idea to concrete counts of machines, disks and bandwidth, checking failure behaviour at every step.
- [load-balancing](references/load-balancing.md): Spread requests in layers (between sites, then between tasks) so that no location or task is the limit while others sit idle.
- [managing-load](references/managing-load.md): Load balancing, autoscaling and load shedding all steady the same load, so configure and monitor them as one system.
- [handling-overload](references/handling-overload.md): Every service will be offered more than it can do; decide in advance what it degrades, rejects and retries.
- [cascading-failures](references/cascading-failures.md): A failure that grows by positive feedback: losing some capacity raises load on the rest until they fail too.
- [distributed-state](references/distributed-state.md): Whenever processes must agree (leader, lock, membership, commit, config), use a proven consensus system rather than heartbeats and timeouts.
- [data-integrity](references/data-integrity.md): The goal is that users can get correct data when they expect it; what matters is a proven restore, not a backup.
- [data-pipelines](references/data-pipelines.md): Run a pipeline as a service: end-to-end SLOs, safe reprocessing, staged change and a plan for late or wrong data.
- [periodic-scheduling](references/periodic-scheduling.md): Making cron reliable means replicating a small piece of state and never being unsure whether a job was launched.

## Change

- [release-engineering](references/release-engineering.md): The discipline of turning reviewed source into running software repeatably, so that no release is a one-off.
- [configuration](references/configuration.md): Configuration is the human interface for changing system behaviour without a rebuild; treat it as user-facing design and as production change.
- [testing-for-reliability](references/testing-for-reliability.md): Testing reduces uncertainty about how a change will behave; the more reliability you need, the more you need to test.
- [canarying](references/canarying.md): A partial, time-limited deployment of a change, compared against an unchanged control, to decide whether to continue.
- [launches](references/launches.md): A launch is any change users can see; a light, repeatable review catches the predictable ways it can fail.

## Teams and organisation

- [engagement-model](references/engagement-model.md): How an SRE team decides which services to support, how it gets into them, what both sides owe each other, and how it leaves.
- [training-and-onboarding](references/training-and-onboarding.md): Bring SREs to safe on-call with a deliberate, hands-on curriculum, then keep everyone current.
- [team-lifecycles](references/team-lifecycles.md): How an SRE function grows from no SREs to many teams, and how teams are split, staffed and kept healthy.
- [organizational-change](references/organizational-change.md): Getting people to change how they work, using change models as lenses, incremental delivery and adoption treated as part of the product.
- [adoption-roadmap](references/adoption-roadmap.md): Adopting SRE in an existing organisation: evolve what is there, start where reliability matters, and check maturity as you go.
- [communication](references/communication.md): Keep information flowing inside SRE, with developers and with customers, as deliberately as data flows through production.
- [lessons-learned](references/lessons-learned.md): Cross-cutting lessons from two decades of Google SRE and from other high-reliability industries.

_Created using Anthropic Claude._
