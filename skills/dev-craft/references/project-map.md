# Project map (`docs/PROJECT-MAP.md`)

The one file a new session reads to know the project's scope: what exists, what was decided, and what is left.
It holds only what code, tests and git cannot tell: reasons, owner decisions, and work noticed but not done.
Code structure belongs to the code (and CodeGraph); history belongs to git. Keep it short enough to read in one
go; when a section grows past a screen, drop rows that no longer matter rather than add detail.

Finalize (Standard and Large) updates the rows the task touched, in the same diff as the code, so it reaches git
and every machine and agent sees it. The map is opt-in per project: create it from the template below when the
project's AGENTS.md/CLAUDE.md asks for one (`Project map: docs/PROJECT-MAP.md`) or the user does. A repo you do not own should not get files it did not ask for.
Trivial tasks leave it alone. Write facts with a date and a source; never copy a whole brief or session log into it.

## Template

```markdown
# Project map

Read first in every session; updated at the end of every Standard or Large task. Code structure: read the code.

## Areas

| Area | What exists (user-visible) | Key rules | Tests | Last task |
|---|---|---|---|---|
| <feature area> | <what a user can do today> | <business rules that are not obvious from code> | <test file or e2e spec> | <date> <slug> |

## Decisions

Owner decisions and hard-to-reverse choices. Do not undo one without asking; add a line when one changes.

- <YYYY-MM-DD> <area>: <decision>, because <reason>. (<who decided>, <task slug or PR>)

## Ideas and follow-ups

Only what the task could not settle: a product decision for the owner, work outside the write scope, or a new
feature idea. Bugs found during a task are fixed in that task, with a test, not listed here.

- <YYYY-MM-DD> <area>: <issue or idea>. Needs: <owner decision | write scope | new task>. Evidence: <path:line, test, or observation>.
```

A bug, gap or missing test found while working is fixed in the same task, with a test, unless fixing it needs a
product decision, is destructive, or is outside the write scope. Only those go under Ideas, each saying which.
