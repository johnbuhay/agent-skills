# Technical Debt
Shortcuts in design or implementation behave like financial debt: they buy speed now and charge interest, in extra effort, on every change that touches them afterward, until someone pays down the principal.

## Key ideas
- Ward Cunningham's original metaphor was narrow and specific: shipping your current best understanding of a problem as code is fine, like taking a loan, as long as you go back and rework it once you understand the domain better. The "debt" is the gap between your current code and your current understanding, and the interest is the extra cost of building further on a shaky foundation.
- The metaphor has since broadened in common use to cover almost any shortcut, workaround, or deferred cleanup, which is useful for communicating with non-engineers but loses the precision of the original: not all debt comes from evolving understanding, and conflating all forms makes prioritization harder.
- Martin Fowler's technical debt quadrant crosses two independent axes: deliberate vs. inadvertent (did you choose the shortcut knowingly, or did it emerge from not knowing better) and reckless vs. prudent (was it a sound trade-off given the constraints, or a bad one regardless of intent). The four cells are not equally forgivable: reckless-deliberate ("we don't have time for design") is the worst because the team knew better and chose not to act; prudent-inadvertent ("now we know how we should have done it") is the most benign, almost a natural cost of learning.
- Debt accrues interest because every future change to the affected area costs more than it would on clean code: more time to understand it, higher risk of breaking something nearby, more defensive code written around it rather than fixing it. Unlike financial debt, the interest rate is not fixed — it tends to compound as more code accumulates on top of the shortcut.
- Debt that stays invisible is debt that never gets repaid: if the only people who know a shortcut exists are the ones who wrote it, it never competes for priority against features. Visibility (a tracked ticket, a code comment, a debt register) turns invisible interest into a line item someone can decide to pay.
- The Boy Scout Rule — leave the code a little better than you found it — is the opportunistic repayment strategy: every time you touch a file for an unrelated reason, pay down a small piece of its debt. It scales well because it piggybacks on work already planned, but it only reaches code that gets touched, so some debt will never be paid this way.
- Dedicated repayment (a sprint, a chunk of capacity, a stated allocation) is the deliberate strategy for debt that opportunistic cleanup won't reach — high-interest debt in rarely-touched but critical code, or debt large enough that a drive-by fix would be too risky. It competes directly with feature work for budget, which is exactly why it needs to be visible to be funded.
- Taking on debt deliberately is sometimes the right call — shipping a prudent-deliberate shortcut to hit a real deadline, with a plan to repay it, is a legitimate trade-off, not a failure of discipline. The failure mode is taking on debt without the discipline to track it or ever repay it.

## How to apply
1. When you take a shortcut, say so out loud and classify it (deliberate/inadvertent × reckless/prudent) — this alone changes how it gets treated later.
2. Make debt visible: a ticket, a `// TODO(debt):` with a reason, or an entry in a tracked register beats a shortcut nobody remembers taking.
3. Default to the Boy Scout Rule for debt in code you're already touching; reserve dedicated time for debt that's high-interest or in code nobody else has a reason to touch.
4. When estimating new work in debt-laden code, include the cost of the debt in the estimate rather than absorbing it silently — this is what eventually earns the team time to pay it down.
5. Periodically audit for debt that has gone from prudent to reckless as circumstances changed (e.g., a shortcut that was fine at 10 users is not fine at 10 million).

## Watch out for
- Using "technical debt" as a blanket excuse for anything the team doesn't like about the code, which empties the term of its usefulness for prioritization.
- Letting debt stay invisible because surfacing it feels like admitting a mistake — the cost of silence compounds faster than the cost of the admission.
- Treating all debt as equally urgent; reckless-deliberate debt in a hot path deserves priority that prudent-inadvertent debt in a stable, rarely-changed module does not.
- Paying down debt by rewriting from scratch when targeted refactoring would do — a full rewrite re-opens all the risk a loan was meant to avoid.

## Related
[craftsmanship-manifesto](craftsmanship-manifesto.md), [simple-design](simple-design.md), [dry-yagni-and-composition](dry-yagni-and-composition.md)

## Sources
- Ward Cunningham, "The WyCash Portfolio Management System" (OOPSLA 1992 experience report) — originated the debt metaphor
- Martin Fowler, "TechnicalDebtQuadrant" — https://martinfowler.com/bliki/TechnicalDebtQuadrant.html
- Refactoring, Martin Fowler (1999, 2nd ed. 2018)
- Clean Code, Robert C. Martin (2008) — the Boy Scout Rule

_Created using Anthropic Claude._
