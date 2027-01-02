---
name: work-log
description: Keep the monthly work log in log/ up to date with STAR entries (Situation, Task, Action, Result) that feed performance reviews. Use proactively, without being asked, whenever work with a lasting outcome finishes or changes state - a PR opened, merged or closed, a ticket or change request moved, an incident report, investigation or research report written, a script, skill or plugin built, a rollout done - and whenever a hook, `scripts/work-log.py check` or a session-start note says work is unlogged. Also use when the user asks to add, fix or review work-log entries, estimates or impact numbers.
---

# work-log

The log lives in `log/`, one file per month: `log/YYYY-MM-<suffix>.md` (suffix and orgs come from
`config/work-log.work.yaml`). Entries are newest first. Tool: `scripts/work-log.py` (`--help`;
`docs/work-log.md`). Do this as part of the work, not as a separate favour: the user should never have
to remember to ask.

## When to write or update an entry

- After finishing (or materially advancing) work that has an outcome: PR opened, merged or closed;
  change request or ticket moved; incident report, investigation or research report written; script,
  skill or plugin built; change rolled out; a decision made from a report.
- When a hook says "Work log: this work has no entry in log/ yet" (the Stop hook blocks once per item):
  write the entry now, without asking the user, then carry on.
- Several related items (a PR plus its ticket and a report) are one entry. Tiny edits, questions,
  and exploratory chat are not entries. Not worth logging: `scripts/work-log.py skip <id>`.
- When an entry's facts change (PR merged, review approved, rollout verified), update that entry, same
  heading, with `add` (it replaces the entry with the same title).

## Entry format

Heading `## YYYY-MM-DD: Title` or `## YYYY-MM-DD to YYYY-MM-DD: Title` (the end date picks the month),
then labelled paragraphs:

```markdown
## 2026-12-21: Short title naming the work

**Situation.** What prompted it: ticket, incident, deadline, who asked (by role, not name), and the
problem before the work. One to three sentences.

**Task.** What you were responsible for delivering.

**Action.** What you did, concrete and specific: files, repos, PRs, tickets, decisions, in bullets. Say
which parts were yours and which a teammate's.

**Result.** Measured: numbers from GitHub, Jira, git or output (PR size, merge time, clusters, pages,
tests). Then what is not verified or not done.
```

Optional trailing line `Artifacts: <paths>` (ops/, projects/ directories the entry covers: the check
treats a directory as logged once its name appears anywhere in the log) and `PRs: repo#N, #M`.

## Rules for the content

1. **Facts only.** Take them from the PR, ticket, file, command output or this session. Never invent
   numbers, outcomes, dates, reviewers or impact. Look things up (`gh pr view`, Jira, `git log`) rather
   than guessing; if you cannot, write it as unknown.
2. **Mark uncertainty in place:** `**[confirm]**` for something the user should correct (role,
   motivation, outcome), `**[unverified]**` for something not checked in the source. Resolve a mark when
   evidence arrives and delete it.
3. **Credit accurately.** Check who authored a PR (`gh pr view N --json author,commits`) before saying
   the user did it; say "you added 8 of its 9 commits" when that is the truth.
4. **Impact is measured or self-reported, kept apart.** Measured numbers go in Result. The user's own
   estimates (time saved, hours by hand, adoption) go in the month's `## Self-reported estimates`
   section, labelled as estimates; ask the user for them when missing (a short question with ranges),
   never fill them in yourself.
5. **Refer to teammates by role**, not by name, and keep credentials, tokens, cookie values and personal
   data of other people out of the log.
6. **Do not publish.** The log is local. Entries mention internal tickets and infrastructure; the
   month file's notice line says to keep it internal until reviewed.
7. Do not edit between `<!-- stats:begin -->` and `<!-- stats:end -->`: `work-log.py stats --write`
   regenerates it from GitHub (the Stop hook does this).

## Procedure

1. `./scripts/work-log.py check` shows incomplete entries and unlogged PRs / `ops/` directories.
2. Gather facts: `gh pr view <n> --repo <owner/repo> --json title,state,author,additions,deletions,changedFiles,reviews,createdAt,mergedAt`, Jira via the Atlassian tools, `git log`, the files the work produced.
3. Write the entry to a scratch file, then `./scripts/work-log.py add --file <file> --dry-run`, then without
   `--dry-run`. Output names the month file and warns about missing STAR parts.
4. If the work is long running, write the entry when it starts to matter and update it at the end.
5. Tell the user in one line what was logged (month file, entry title) and any open `[confirm]` they can
   resolve. Do not ask permission to log.

## Month end

When a month closes, run `./scripts/work-log.py check --month YYYY-MM`, resolve what you can from
GitHub and Jira, ask the user for estimates only where a number is still missing, and make sure
`## Open items` lists what remains. Never delete entries; replace them.
