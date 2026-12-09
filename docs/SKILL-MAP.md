# Skill map

What each skill and agent is for, how much it is used, how it is tested, and why it last changed. Read this first
for any skill or agent work (`skill-creator`); update it in the same change.

Uses = calls in `~/.claude/usage-log.jsonl` (Skill and Agent tools, 2026-10-18 to 2026-12-06). Slash-command
skills (marked /) and skills read from inside other skills are not logged that way, so 0 there means "not
measured", not "unused". Cases = files in `skills/<name>/eval/cases/`. Words = `SKILL.md` word count.

## Skills

| Skill | Job | Uses | Cases | Words | Last change (why) |
|---|---|---|---|---|---|
| dev-craft | Entry skill for every change to what code does | 148 | 23 | 1554 | 2026-12-09 description: size is not a reason to skip it (trigger suite: ordinary requests 7/10 → 10/10 Sonnet, 5/5 Opus; quiet 12/12 and 6/6) |
| debugging-and-error-recovery | Bugs whose cause is not known yet | 14 | 1 | 1554 | 2026-12-09 description: used together with dev-craft, not instead of it (bug request now loads dev-craft 2/2, was 0/2) |
| ui-craft | Full 10-phase frontend pipeline | 9 | 2 | 3030 | 2026-11-16 descriptions lead with "Use when" |
| documentation-engineering | ADRs, runbooks, docs-as-code | 8 | 1 | 266 | 2026-12-06 no change: new case d01 (client user guide) passes on master, 2/2 (`eval/results.md`) |
| devops-automation | Deploy, rollback, CI/CD shape, IaC choices | 6 | 0 | 1189 | 2026-11-16 descriptions |
| skill-creator | Create, improve, retire skills and agents | 6 | 2 | 718 | 2026-12-06 generality step: one project's evidence is not yet the fix (user correction; s02 3/3 before and after, so unmeasured) |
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
| code-reviewer | Read-only review of a finished diff | 4 (+6 as `Code Reviewer` before 11-12) | 2026-11-12 real subagent frontmatter, read-only |
| verifier | Fresh independent run of a finished slice | 5 | 2026-11-24 dispatched by dev-craft TEST step |
| ui-verifier | Screenshots and reference comparison for UI | 0 | 2026-12-06 skill gate blocks the main session's first Playwright call and points here (tests/test_skill_gate.py) |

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
- 2026-12-06 `skill-gate.sh` and `skill-routes.tsv` live in `tools/hooks/` with tests (installed copy:
  `~/.claude/hooks/`, backups `*.bak-20261206`). Each block fires once per session so "say why and retry" works
  (it was 2, which re-blocked the stated reason); `/tmp` and scratchpad writes pass; review/research/explain
  prompts get the reminder without the block; the main session's first Playwright call is blocked once toward
  `ui-verifier` (subagent calls carry `agent_id` and pass). Evidence: tests 4/8 → 8/8; real sessions
  2026-10-18..12-06 had 612 browser calls in the main context, 0 in subagents, 0 ui-verifier dispatches.
- 2026-12-06 Real-session behaviour is measured with `tools/usage_report.py` (transcripts), not only the usage
  log; it skips `api-request-blob` copies, which double-counted 178 browser calls in a first ad-hoc count.
- 2026-12-06 Generality over one project: the skills run in repos the user does not own (team, client, open
  source). So the project map is opt-in: dev-craft creates `docs/PROJECT-MAP.md` only when the project's
  AGENTS.md/CLAUDE.md asks for one (the AGENTS.md draft template carries the line); same spirit as t13 (offer
  an AGENTS.md draft, never create it unasked). An "offer it once" clause was tried and dropped: 0/2 after runs offered. Environment facts the user states are
  proposed as a dated AGENTS.md line, never written unasked; a dated fact is re-confirmed before it decides
  anything destructive. Supersedes the same-day "create it, do not offer" (fitted to one project).
- 2026-12-06 Routing: reviews in the main session go to dev-craft (review mode), matching
  code-review-and-quality's own description; built-in and plugin reviewers and `/ship` run only when the user
  names them. Removed 9 unreferenced files (REPORTS/, five one-off tools, `skills/references/cost-routing.md`);
  `specs/` stays (live Spec Kit state, `.specify/` exists); `PLAN.md` marked done.
- 2026-12-07 Control first (from superpowers' writing-skills, and three local cases): a new case runs on master
  before any edit; if the control passes, the skill is left alone. Dropped this way: a client user-guide edit
  (d01), a generality-case edit (s02 kept on the user's instruction only), and a `/setup-project` skill (t22:
  dev-craft with its AGENTS.md template already adds one block, keeps the team's text, takes the gate from CI).
  Setup is a routing row in `AGENTS-TOOLS.md` instead. Policy text: `skills/dev-craft/eval/POLICY.md`.
- 2026-12-07 `code-review-and-quality` retired to `skills/_archive/` (owner's go; reverses the 2026-11-12
  "kept"). Evidence: the `code-reviewer` agent carries its own complete copy of the method and cannot load the
  skill (no Skill tool, no shell for its `git diff` steps); 5 loads in 7 weeks; its only case was a state stub.
  Review now has two homes: dev-craft's review step (`references/review.md`) and the `code-reviewer` agent.
  ui-craft's review phase, ship-release, debugging and the installer template point to the agent. Its two shared
  references (`false-positives.md`, `prompt-defense.md`) moved with it. Bring it back with `git mv` if a main-session
  eight-axis pass is missed.
- 2026-12-09 dev-craft's description no longer says "non-trivial": transcripts showed the agent skipping it with
  "small single-file change" and then shipping a refactor without running the tests. The skill's own Trivial
  path covers small changes. Quiet cases now include near-misses (a comment, a "why" question): keep them in the
  suite so a looser description cannot buy trigger points by firing on everything.
- 2026-11-29 Plugin manifests live in `.claude-plugin/`; `plugin.json` lists agents by path so
  `agents/README.md` and `AGENT_TEMPLATE.md` are not loaded as agents.

## Ideas

Noticed, not done. Each needs its evidence before it becomes a change.

- (Closed 2026-12-06) Long sessions skipped `verifier`: after the 2026-11-29 skill-gate restatement, verifier
  ran in every dev-craft session that followed (5 runs, armorify-ppe, 11-29..12-03), 0 before. Small sample.
- s01 (skill-creator) and t16 (dev-craft) barely separate before from after on tiny fixtures; harder fixtures would
  make them useful (`skills/skill-creator/eval/results.md`, `skills/dev-craft/eval/load-budget.md` Round 4).
- Agents under test start nested, unsandboxed `run_behavior.py` / `claude -p` runs when a skill tells them to
  measure (s01 after arms); cheap so far ($0.08 each), but nothing caps the nested spend.

- Re-run `tools/usage_report.py` after a week of real UI work: ui-verifier dispatches and main-context browser
  calls should move from 0 / 612 (2026-10-18..12-06 baseline).
- dev-craft reference files are almost never read in real work: 45 dev-craft sessions read `workflow.md` and
  `phases-large.md` twice each, nothing else. Not acted on (2026-12-06): the must-follow lines (verifier and
  ui-verifier dispatch, failure examples, risk flag) are already inline in `SKILL.md` and restated by the hook; no
  real session broke a reference-only rule yet. Act when `usage_report.py` or `/lessons` shows one.
- VI/EN copy quality (client: "Vietnamese like a machine", hansa-global): the fix that worked is in hansa 2697f2f
  (HR's own words from their spreadsheets, no literal translation, no developer jargon). Candidate for
  `dev-craft/references/idioms/i18next.md`; needs a case first (a fixture with machine-like `vi` strings).
- Spreadsheet imports (hansa `.xlsm` payroll): not routed to `project-discovery` on purpose; it is 169 generic
  words (sheet → entity) and would not have helped. Rework or archive it before routing anything to it.
- Root `context.md` glossary holds invented entries (Session = JWT cookie); it is not installed with the skills, so
  agents rarely see it. Fix or drop it the next time ui-craft or SHARED.md is edited.
- Generality, state on 2026-12-06: (1) stacks: t21 runs the usual task on a Node repo, 4/4 (stack, gate and
  conventions read from the repo); Go, Java and others are still untested (no toolchain on the eval machine).
  (2) Routing words in `skill-routes.tsv` are English-only, but `usage_report.py` shows 0 of 36 code-editing
  sessions without dev-craft, Vietnamese prompts included: no fix needed while that number stays near 0. (3) The
  browser gate stays Playwright-only on purpose: other browser tools act in the user's own signed-in browser, and
  ui-verifier cannot do that job. (4) UI rules assume a web app (1440/390, reference sites): write the mobile or
  desktop variant when the first such project gives evidence, not before.
- context-engineering, dispatching-parallel-agents, image-to-design-spec, project-discovery: 0 logged uses in 6
  weeks. Before merging or archiving, check whether dev-craft reads them as files (not logged).
- 9 of 18 skills have no eval case, including product-thinking (2043 words) and devops-automation.
- `tools/validate_skills.py` and `validate_agents.py` fall back to a simple parser without PyYAML that misreads
  nested frontmatter (false errors); the tests now refuse to run without PyYAML, the validators do not.
- No `icon` for the plugin; only matters for a plugin-directory submission.
- External research 2026-12-07 (official docs + superpowers, mattpocock/skills, anthropics/skills, addyosmani/agent-skills):
  12 findings with a proposed change and proof each, in `docs/RESEARCH-2026-12-external.md`. Highest value: a per-repo
  setup skill (#1), `skills:` preload so code-reviewer stops carrying a second copy of the review method (#2), a
  forked `ui-check` skill (#3), `claude plugin eval` for new cases (#4).
- `claude plugin eval` works since 2026-12-07 (sandbox packages installed). Cases live in `evals/`: `node-stack`
  and ten `trigger-*` cases on the Node fixture (run with `--scaffold --allow-tools Bash Write Edit --no-publish`).
- **Main skill does not load on its own in a clean profile** (plugin only, no user AGENTS.md, no hook): dev-craft
  fired on 0/10 Sonnet runs and 0/5 Opus runs of five ordinary requests (bug, feature, feature with tests,
  refactor, review) and on 3/3 when named; quiet cases 8/8 quiet. On `node-stack` the score was the same with and
  without the plugin (1.0 vs 1.0, 3 runs each; the three graders are basic). The earlier "9/10" trigger test asked
  a subagent what it would pick, not what a session does. Fix: `hooks/hooks.json` ships the prompt reminder with the plugin, plus a review route in
  `skill-routes.tsv`. Measured 2026-12-09 (Sonnet, 2 runs per case, `--ablation none`): ordinary requests 0/10 →
  7/10 (feature 2/2, feature with tests 2/2, review 2/2, refactor 1/2, bug 0/2), named 2/2, quiet cases still 8/8.
  The bug miss may be routing working as written (cause unknown → `debugging-and-error-recovery`); the grader
  counts only dev-craft. Next: a larger fixture, and the same suite on Opus.