# Pair and Mob Programming
Two or more people working on the same code at the same time trade some raw typing speed for continuous review, shared context and faster learning.

## Key ideas
- In pairing, the driver types while the navigator watches for bugs, naming issues, missed edge cases and better approaches, and the two swap roles often so neither one zones out into passive spectating.
- Ping-pong pairing fuses this with test-driven development: one person writes a failing test, the other makes it pass and writes the next failing test, so authorship and review alternate every few minutes.
- Mobbing puts the whole team at one machine with one keyboard and one navigator driving the design out loud; it trades individual throughput for the fastest possible spread of a hard decision or a risky change across every person who will own the consequences.
- The real return on pairing and mobbing is not code typed per hour, it is defects that never get committed, knowledge that stops living in one person's head, and onboarding that happens by doing instead of by reading.
- Both practices earn their cost most clearly on work where a mistake is expensive or a misunderstanding is likely: unfamiliar domains, security-sensitive changes, gnarly concurrency bugs, and the first weeks of a new hire's ramp-up.
- Solo work is usually more efficient for well-understood, low-risk, mechanical tasks where a second person adds latency without adding insight; forcing pairing onto that kind of work is how teams sour on the practice.
- Remote pairing changes the economics: screen-sharing latency and the loss of casual shoulder-taps make short, scheduled pairing sessions work better than an all-day default.

## How to apply
1. Default to solo for routine, low-risk work and reach for pairing or mobbing deliberately for the categories above, not as a blanket policy.
2. Rotate the driver/navigator roles on a timer (ping-pong pairing does this naturally through the red-green-refactor cycle) so both people stay engaged.
3. Use mobbing for a specific decision point — a design spike, an incident postmortem fix, a tricky migration — then disband back to normal work once the shared understanding is established.
4. Pair new hires with different teammates across their first weeks rather than with one buddy the whole time, so they absorb the team's range of style and judgment, not just one person's.
5. When a manager asks for utilization numbers, report the defects avoided and the ramp-up time saved, not hours worked, since that is the actual claim being made for the practice.

## Watch out for
- Treating pairing as a flat 2x cost ignores that the comparison isn't pairing versus one person working alone successfully — it's pairing versus one person working alone, shipping a bug, and a second person (or an incident) discovering it later at a much higher cost.
- Mobbing all day, every day, for routine work burns out the team and wastes the navigators' time; reserve it for moments that justify the whole team's attention.
- A silent, disengaged navigator is not pairing, it is one person working while another watches; if roles aren't rotating and both people aren't thinking, stop and ask why.
- Imposing pairing as a surveillance mechanism ("so we know people are working") destroys the trust the practice depends on and turns a quality tool into a morale problem.

## Related
[code-review-practice](code-review-practice.md), [continuous-delivery-and-feature-flags](continuous-delivery-and-feature-flags.md)

## Sources
- Extreme Programming Explained, Kent Beck (1999, 2nd ed. 2004) — pair programming as an XP practice
- Mob Programming: A Whole Team Approach, Woody Zuill — the named origin of mob programming

_Created using Anthropic Claude._
