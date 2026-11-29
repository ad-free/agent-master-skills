# Skill map

What each skill and agent is for, how much it is used, how it is tested, and why it last changed. Read this first
for any skill or agent work (`skill-creator`); update it in the same change.

Uses = calls in `~/.claude/usage-log.jsonl` (Skill and Agent tools, 2026-10-18 to 2026-11-29). Slash-command
skills (marked /) and skills read from inside other skills are not logged that way, so 0 there means "not
measured", not "unused". Cases = files in `skills/<name>/eval/cases/`. Words = `SKILL.md` word count.

## Skills

| Skill | Job | Uses | Cases | Words | Last change (why) |
|---|---|---|---|---|---|
| dev-craft | Entry skill for every non-trivial code change | 143 | 20 | 1506 | 2026-11-29 task lists: per-task risk flag and progress table; bugs found are fixed in the task (t18 4/10 → 10/10) |
| debugging-and-error-recovery | Bugs whose cause is not known yet | 14 | 1 | 1554 | 2026-11-12 skills consolidation |
| ui-craft | Full 10-phase frontend pipeline | 9 | 2 | 3030 | 2026-11-16 descriptions lead with "Use when" |
| documentation-engineering | ADRs, runbooks, docs-as-code | 8 | 0 | 266 | 2026-11-12 skills consolidation |
| devops-automation | Deploy, rollback, CI/CD shape, IaC choices | 6 | 0 | 1189 | 2026-11-16 descriptions |
| code-review-and-quality | Reviewer agents' eight-axis review | 5 | 1 | 2151 | 2026-11-16 descriptions |
| skill-creator | Create, improve, retire skills and agents | 4 | 1 | 637 | 2026-11-29 rewritten as an evidence + eval loop; it pointed to a missing runner and the old router (s01 5/6 → 12/12) |
| accessibility | WCAG 2.2 AA design and audit | 3 | 0 | 934 | 2026-11-12 skills consolidation |
| fe-visual-loop | Reference-first screen design and proof | 3 | 5 | 1347 | 2026-11-28 design lock once per project (evals v04-v06) |
| verification-before-completion | Completion gates outside dev-craft, evidence ledger | 2 | 2 | 433 | 2026-11-25 ship → ship-release rename |
| product-thinking | Vague idea → `PRODUCT.md` | 1 | 0 | 2043 | 2026-11-16 descriptions |
| context-engineering | Long sessions, handoff, resume | 0 | 3 | 1476 | 2026-11-12 skills consolidation |
| dispatching-parallel-agents | Independent tasks in parallel subagents | 0 | 0 | 591 | 2026-11-16 descriptions |
| image-to-design-spec | Screenshot → tokens, layout, components | 0 | 0 | 1050 | 2026-11-12 skills consolidation |
| project-discovery | Spec files → `DOMAIN.md` | 0 | 0 | 169 | 2026-11-12 skills consolidation |
| eval-harness | Golden-case schema for skill evals | 0 | 0 | 1480 | 2026-11-12 kept: `tools/validate_eval_cases.py` reads its schema |
| ship-release / | Tests, diff review, version, changelog, PR | – | 0 | 1125 | 2026-11-25 describe what it actually does |
| lessons / | Repeated mistakes → rules, skill steps or evals | – | 0 | 458 | 2026-11-24 added |
| retro / | Weekly retrospective from git history | – | 0 | 99 | 2026-11-12 skills consolidation |

## Agents

| Agent | Job | Uses | Last change (why) |
|---|---|---|---|
| code-reviewer | Read-only review of a finished diff | 3 | 2026-11-12 real subagent frontmatter, read-only |
| verifier | Fresh independent run of a finished slice | 0 | 2026-11-24 dispatched by dev-craft TEST step |
| ui-verifier | Screenshots and reference comparison for UI | 0 | 2026-11-24 dispatched by dev-craft and fe-visual-loop |

## Decisions

Do not undo these without new evidence; add a dated line when you make or reverse one.

- 2026-11-12 D1-D8 in `PLAN.md`: zero-use agents archived; bug-hunting, testing-strategies, api-design,
  tdd-seam folded into dev-craft references; playwright-skill archived (Playwright MCP covers it); local
  skill-creator and code-review-and-quality kept; Inter allowed for app/admin, discouraged for marketing.
- 2026-11-12 `eval-harness` kept in place because `tools/validate_eval_cases.py` reads its schema.
- 2026-11-29 Repo-only rules (the `Gate:` line) live in `CLAUDE.md`: `AGENTS.md` here is also the user-level
  policy linked into every project.
- 2026-11-29 Project scope for dev-craft lives in each project's `docs/PROJECT-MAP.md`, in git (not in
  `.dev-craft/`, which is git-excluded), so every machine and agent sees it.
- 2026-11-29 Bugs found inside the write scope are fixed in the same task, not listed as follow-ups (your rule in
  hansa-global and armorify); when the agent cannot ask, the narrower data access is the default.
- 2026-11-29 Plugin manifests live in `.claude-plugin/`; `plugin.json` lists agents by path so
  `agents/README.md` and `AGENT_TEMPLATE.md` are not loaded as agents.

## Ideas

Noticed, not done. Each needs its evidence before it becomes a change.

- Real long sessions (12-22 prompts, 2,000-7,000 events after the one dev-craft load) skipped `verifier` on
  risk-flagged work. Not reproduced by t18 (3 tasks) or t19 (3 prompts): master dispatches it in both. Not caused
  by compaction (403884d5 never compacted). Applied 2026-11-29: `~/.claude/hooks/skill-gate.sh` (outside this
  repo; backup `skill-gate.sh.bak-20261129`) restates the task-list rules on every prompt once dev-craft is loaded
  (~75 tokens, 0.04 s on a 28 MB transcript). Unproven until the next real long session: check its progress table
  and whether `verifier` ran on flagged tasks.
- s01 (skill-creator) and t16 (dev-craft) barely separate before from after on tiny fixtures; harder fixtures would
  make them useful (`skills/skill-creator/eval/results.md`, `skills/dev-craft/eval/load-budget.md` Round 4).
- Agents under test start nested, unsandboxed `run_behavior.py` / `claude -p` runs when a skill tells them to
  measure (s01 after arms); cheap so far ($0.08 each), but nothing caps the nested spend.

- verifier and ui-verifier show 0 uses since 2026-11-24 while dev-craft ran 143 times: check whether dev-craft
  dispatches them when it should (evidence: usage log; t15 covers ui-verifier dispatch only).
- context-engineering, dispatching-parallel-agents, image-to-design-spec, project-discovery: 0 logged uses in 6
  weeks. Before merging or archiving, check whether dev-craft reads them as files (not logged).
- 9 of 19 skills have no eval case, including product-thinking (2043 words) and devops-automation.
- `tools/validate_skills.py` and `validate_agents.py` fall back to a simple parser without PyYAML that misreads
  nested frontmatter (false errors); the tests now refuse to run without PyYAML, the validators do not.
- No `icon` for the plugin; only matters for a plugin-directory submission.
