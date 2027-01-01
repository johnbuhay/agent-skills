# Code Review Practice
A second set of eyes is excellent at catching design and intent problems, and a poor substitute for the automated tests that should catch line-level bugs.

## Key ideas
- Human reviewers are good at questions a test can't ask: does this belong here, does the name mislead the next reader, is this the right abstraction, does this duplicate something that already exists elsewhere, does this change match what the ticket actually asked for.
- Human reviewers are a weak backstop for off-by-one errors, null checks and edge cases; those are cheaper and more reliably caught by a test written before or alongside the code, and leaning on review to catch them trains everyone to skim instead of think.
- Review effectiveness drops sharply past a certain diff size: once a change grows past a few hundred lines, reviewers physically cannot hold the whole thing in mind and start rubber-stamping; several industry studies on review effectiveness converge on this even though the exact threshold varies by codebase and language.
- Latency matters as much as size: a review that sits for days loses context for both the author and reviewer and blocks the batch-size discipline that trunk-based development depends on; fast review of small diffs beats slow review of large ones on every axis that's been measured.
- Good review feedback distinguishes a defect ("this will throw on an empty list") from a style or taste preference ("I'd have named this differently"); conflating the two either forces unnecessary churn or, worse, trains authors to dismiss real findings as someone's preference.
- The author carries real responsibility for making a review easy: a tight diff scoped to one concern, a description that states what changed and why, and a self-review pass before handing it off (catching the comment he left in, the debug print, the obviously wrong variable name) all multiply the value of the reviewer's limited attention.

## How to apply
1. Keep diffs small and single-purpose; split a change that does two things into two reviews even if it's more commits.
2. Write a description that states the problem, the approach, and anything a reviewer should look at closely — not just a restatement of the diff.
3. Self-review the diff before requesting review, as if you were the reviewer seeing it cold.
4. In comments, label severity and distinguish "this is wrong" from "this is my preference, take or leave it" so authors can triage quickly.
5. Turn around a review request within a working day; if a reviewer can't get to it soon, say so and let the author reassign or proceed with another reviewer.
6. Push the bug-catching work you'd normally do in review into tests where it's cheaper and runs on every future change, not just this one.

## Watch out for
- Nitpick-only reviews that leave real design problems unaddressed because the reviewer only read line-by-line and never stepped back to ask whether the approach is right.
- A large, stale PR that's been open for a week accumulates review debt the same way a long-lived branch accumulates merge debt; treat it as a signal to split it, not to power through.
- Review as pure gatekeeping (a reviewer blocking on personal style preferences with no team-agreed standard behind them) erodes trust in the process; settle style questions with a linter or a documented convention, not a review thread.
- Skipping self-review because "the reviewer will catch it" wastes the reviewer's attention on things the author could have caught in ten seconds.

## Related
[pair-and-mob-programming](pair-and-mob-programming.md), [trunk-based-development-and-ci](trunk-based-development-and-ci.md), [definition-of-done-and-quality-gates](definition-of-done-and-quality-gates.md)

## Sources
- Best Kept Secrets of Peer Code Review, Jason Cohen / SmartBear (2006) — research on review size and effectiveness thresholds
- Accelerate, Nicole Forsgren, Jez Humble, Gene Kim (2018) — review latency and batch size connected to delivery performance

_Created using Anthropic Claude._
