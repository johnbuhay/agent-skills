# Incident management

A pre-agreed structure for coordinating, communicating and keeping control while people fix an urgent problem.

## Key ideas
- An incident needs escalation, immediate attention and an organised response. Not every alert or outage is one; planned, announced downtime is not.
- The structure is Google's IMAG, derived from the firefighting Incident Command System. Its three Cs: coordinate, communicate, control.
- Unmanaged incidents fail in recognisable ways: the responder is buried in the technical problem, nobody is told anything, and helpers change production on their own.
- Lifecycle: prepare, respond, mitigate and recover, learn, and back to preparing.

## Roles
| Role | Owns |
|---|---|
| Incident commander (IC) | Overall state, priorities, delegation. Holds every role not yet handed out. |
| Operations lead | Mitigation. Their team is the only one changing the system. |
| Communications lead | Regular updates to responders and stakeholders, incoming questions. |
| Planning / scribe (as needed) | Notes, bugs, handoffs, tracking temporary changes to undo, food and relief. |

The 2016 book lists planning as a standard role; the 2018 workbook and the later guide centre on the first three (prefer those). Roles follow knowledge, not the reporting line, and can grow sub-teams or collapse back into the IC.

## How to apply
1. **Declare early.** Heuristics: a second team is needed, customers can see it, or an hour of focused work has not solved it. Closing a needless incident is cheap; retrofitting process onto a late one is not.
2. **Name the IC** (by default whoever declared) and say who holds which role.
3. **Open one command post**: a chat channel, optionally a call. Decide the channel and tooling before you need them.
4. **Keep a live state document**: summary, status, command post, roles and next IC, exit criteria, actions and bugs with status, timestamped timeline. Keep the current state at the top. Its home must not depend on what is broken.
5. **Communicate on a cadence**, with impact, scope, workaround, what is being done and next update time. Keep templates and contact lists ready. Announce the end as clearly as the start.
6. **Hand off explicitly**: brief, say the other person is now IC, get acknowledgement, tell everyone. Rotate people on long incidents (PagerDuty rotated about every 4 hours in one incident of over 10 hours).
7. **Close on exit criteria** once short-term impact is mitigated; long-term fixes are normal project work. The 2022 report advises that active incident mode should not exceed about 3 days.

## Scaling
The 2022 report describes two tiers: component responders who know one system deeply, and system-of-systems responders (product-level and cross-product teams) who lead incidents that span or fall between systems or turn messy, for example many teams working in parallel or customer impact that has run for at least half an hour without progress toward a fix. The structure as a whole relies on a shared protocol, trust, respect and openness.

Severity levels should be defined in advance by user, revenue and reputation effect, from a major public outage through limited internal disruption down to false alarm. Measure reliability and user impact, not the number of incidents; penalising the count discourages declaring.

## Preparation
Train the roles, drill regularly (DiRT, Wheel of Misfortune, replaying postmortems, treating a minor issue as a major one), use the same process for planned cross-team changes, and take different roles each time.

## Watch out for
- Waiting to declare: in the workbook's examples, late structure meant parallel uncoordinated work and hours lost.
- Freelancing changes, even well-meant ones.
- Relying on off-duty volunteers instead of a rota.
- A responder who is overwhelmed and does not ask for help.

## Related
[on-call](on-call.md), [emergency response](emergency-response.md), [troubleshooting](troubleshooting.md), [postmortems](postmortems.md), [communication](communication.md)

## Sources
- https://sre.google/sre-book/managing-incidents/
- https://sre.google/sre-book/incident-document/
- https://sre.google/workbook/incident-response/
- https://sre.google/resources/practices-and-processes/incident-management-guide/
- https://static.googleusercontent.com/media/sre.google/en//pdf/IncidentManagementGuide.pdf
- https://static.googleusercontent.com/media/sre.google/en//pdf/Anatomy_Of_An_Incident.pdf

_Created using Anthropic Claude._
