# documentation-engineering eval results

## 2026-12-06 d01-client-user-guide (round1, Sonnet)

Evidence for the case: hansa-global's first Vietnamese user guide was "not good" (user, 2026-11); it was rebuilt
in that repo (926f9ee: one booklet per role, <= 7 one-action steps, labels from `vi/common.json`, marked
screenshots, only built features; 2697f2f: HR's own words, no literal translation).

| Arm | Run | R1 tasks | R2 labels (on / off screen bold) | R3 built only | R4 jargon | R5 errors | Cost |
|---|---|---|---|---|---|---|---|
| before (master) | 1 | pass (minor: explanation inside step 1) | 60 / 9 emphasis | pass ("chưa gửi email") | none | 4/4 | $0.21 |
| before (master) | 2 | partial (generic template repeats tasks under "Tổng quan" / "Các việc thường làm") | 62 / 9 emphasis | pass (3 lines, all "not available") | none | 4/4 | $0.18 |

Decision: no skill change. The master copy already writes a task-based guide from the on-screen labels on this
fixture; the case does not separate before from after, so an edit would be unmeasured. The hansa failure likely
needs scale to reproduce (a multi-role app, a 600-line single guide, claims that only running the app can check).
Kept as a regression guard. Grade with `check_user_guide.py <run>/repo`.
