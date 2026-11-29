# Project map (`docs/PROJECT-MAP.md`)

The one file a new session reads to know the project's scope: what exists, what was decided, and what is left.
It holds only what code, tests and git cannot tell: reasons, owner decisions, and work noticed but not done.
Code structure belongs to the code (and CodeGraph); history belongs to git. Keep it short enough to read in one
go; when a section grows past a screen, drop rows that no longer matter rather than add detail.

Finalize (Standard and Large) updates the rows the task touched, in the same diff as the code, so it reaches git
and every machine and agent sees it. Create the file from the template below on the first such task; Trivial
tasks leave it alone. Write facts with a date and a source; never copy a whole brief or session log into it.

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

Noticed during a task, not done. The input for "what should we build or fix next".

- <YYYY-MM-DD> <area>: <issue or idea>. Evidence: <path:line, test, or observation>.
```
