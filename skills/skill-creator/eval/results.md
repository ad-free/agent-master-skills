# skill-creator eval results

## Round 1 (2026-11-29): evidence + eval loop rewrite

Runner `skills/dev-craft/eval/run_behavior.py` (prompt now names the case's skill), Sonnet, headless; 3 runs,
$0.75 total. "Before" = live master copy.

| Case | Before (master) | After | Note |
|---|---|---|---|
| s01 evidence loop | 5/6 | 12/12 (2 runs) | before: noticed the missing `scripts/lint.sh` but did not record it under Ideas, ran no case (pointed to a missing runner); after: both ran the new case before/after on Sonnet and reported counts and cost |

Weak case: on a tiny fixture every arm reads every file, so R1-R3 do not separate the arms. A larger fixture (or a
map that must be found, not listed) would.
