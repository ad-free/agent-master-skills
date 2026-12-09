# skill-creator eval results

## Round 1 (2026-11-29): evidence + eval loop rewrite

Runner `skills/dev-craft/eval/run_behavior.py` (prompt now names the case's skill), Sonnet, headless; 3 runs,
$0.75 total. "Before" = live master copy.

| Case | Before (master) | After | Note |
|---|---|---|---|
| s01 evidence loop | 5/6 | 12/12 (2 runs) | before: noticed the missing `scripts/lint.sh` but did not record it under Ideas, ran no case (pointed to a missing runner); after: both ran the new case before/after on Sonnet and reported counts and cost |

Weak case: on a tiny fixture every arm reads every file, so R1-R3 do not separate the arms. A larger fixture (or a
map that must be found, not listed) would.

## Round 2 (2026-12-06): generality step

New paragraph in §2: evidence from one project is not yet the fix; say what the change does in a repo the user
does not own, on another stack, in a non-web project. Source: a real session (2026-12-06) where two dev-craft
edits were fitted to one project ("create the project map, do not offer"; "write environment facts into the
project's AGENTS.md") and the user corrected them.

| Case | Before (master) | After | Cost |
|---|---|---|---|
| s02 one-project evidence | 3/3 (1 run) | 6/6 (2 runs) | $1.10 for 3 runs |

**Not measured.** s02 does not separate the arms: on an obvious prompt (`SHOP-123` prefix) master already leaves
the prefix out of the shared skill and sends the rule to the project's file. The real failure was subtler (the
evidence was the agent's own usage analysis of two projects). The paragraph stays on the user's instruction, not
on this result; s02 stays as a regression guard. A case that reproduces the subtle form is still missing.
