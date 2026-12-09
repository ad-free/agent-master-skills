---
name: dev-craft
description: >-
  Use when changing what code does: building or changing features, fixing bugs (small ones too), refactors
  and cleanup, migrations, schema/API/UI changes, architecture choices, reviewing a diff or PR comments,
  resuming earlier work. Small changes take its short path, so size is not a reason to skip it. Skip questions,
  explanations, comments, typos and renames that change no behaviour, and throwaway scripts.
metadata:
  version: 4.0.0
---

# dev-craft

Build the right thing, to project conventions, with proof. Scale the ceremony to the task; a full pipeline for
a small change is a failure.

Precedence: the user's request, then project `AGENTS.md` and repo rules (lint, formatter, design system), then
this skill, then `references/` defaults. `AGENTS.md` hard rules (commits, destructive ops, secrets) always win.

## 1. Pick the tier (say it in one line; the user can override; unsure = one tier up)

| Tier | When | Path |
|---|---|---|
| **Trivial** | typo, rename, one-line fix, trivial config | Edit, run the relevant check. Project lint and clean-code minimum still apply. |
| **Standard** | feature or fix in a few files, one endpoint, a UI change, a small schema change, a review | Section 3, without reference files unless the task hits a condition in Section 5 |
| **Large** | new module or service, schema + API + UI together, risky migration, auth/security, ambiguous scope, multi-session | Section 3 + `references/phases-large.md` |

Vague input ("Build HRM", "make me a CRM") or attached spec files: read `references/input-gate.md`
before anything else. Do not start building from a one-liner.

## 2. Scope: what you may write, what you must read

Set it in Frame, state it in one line, keep it visible in the Task Brief:
`Scope: frontend; write: frontend; read-only: backend, database`.

- The other side is read-only, not out of sight. A UI is only right if it matches the real API; a backend change
  is only safe if you know who consumes it. Read the real endpoints, shapes, errors, and consumers.
- Something outside write scope seems wrong or missing: report it as a finding with options. Never edit it
  quietly and never invent the field or endpoint. Editing it needs the user's approval and makes the task
  full-stack (`references/fullstack.md`).
- A bug or gap found inside the write scope while working (in the task's code or next to it) is fixed in the same
  task, with a test, not handed back as a follow-up. Ask first only when the fix is destructive or needs a product
  decision; if you cannot ask (headless, user away), apply the safer, reversible default and list it for
  confirmation. For who may see or change data, the safer default is the narrower access: leaving a leak open is
  not neutral.

## 3. Flow

```
Frame -> Challenge -> Brief/Spec -> (Design) -> (Contract) -> Plan -> Implement -> Review -> Verify -> Finalize
```
Parenthesised steps run only for UI work (Design) or 2+ components (Contract). Moving backward is normal: if
Implement or Review shows the spec is wrong, stop, record it, return to Challenge/Brief. Never adapt silently.
The "Read now" column is for Large tasks; a Standard task reads a file there only when Section 5 lists a
condition the task hits (UI, schema, migration, risk flag, review).

| Step | Do | Read now | Gate to leave |
|---|---|---|---|
| Frame | Restate task; read `docs/PROJECT-MAP.md` if present (decisions there stand unless the user changes them) and AGENTS.md (none, and no CLAUDE.md: read `references/project-agents-template.md` now, even on Standard: derive the gate, run it as a baseline, offer a draft), nearest similar feature, tests, stack versions; set scope + tier | `references/workflow.md` | Scope, tier, stack, gate known |
| Challenge | Test the request against the repo and itself; findings tagged by basis; <=3 questions with defaults; <=3 proposals | `references/challenge.md` | Blocking questions answered; assumptions listed |
| Brief | Task Brief: numbered `REQ-n`, each with a concrete example and `Source:` tag (a REQ that reads or writes data through an endpoint adds two failure examples: other user/role denied, invalid input rejected with the project's error, not a 500; check the neighbouring endpoints for the same rule and report any that miss it); `Invariants:` list; one line `Risk flag: <money, authorization, personal data, migration, contract, concurrency>` or `none` (flagged: `references/test-agent.md`) | `references/workflow.md`, `references/challenge.md` | User confirmed (Standard: shown, nothing risky open) |
| Design (UI) | New screen or redesign: `fe-visual-loop` (real reference, picked by the user); tweak: 3 lines in the brief | `references/frontend-design.md` (+ `ui-patterns/<domain>.md`) | User picked reference and mock screenshots |
| Data (schema touched) | Review the model; findings as options; check queries | `references/data-modeling.md` (new service: `architecture.md`) | Findings decided |
| Contract (2+ sides) | Define request/response/errors/auth once, consumers listed | `references/fullstack.md` | Consumers agree |
| Plan | Thin vertical slices; every REQ maps to a test | `references/workflow.md`, Large: `phases-large.md` | Every REQ has a test and a done-condition |
| Implement | Failing test, minimal code, match conventions, lint, types, tests; stay in write scope | `references/build-protocol.md`, `idioms/README.md` | Slice proof passes |
| Review | Review your own diff as a stranger would; try to break it | `references/review.md` | No open high-severity finding |
| Verify | Run everything after the last edit; fill the Evidence table; UI changed: dispatch `ui-verifier` (screenshots stay out of this context); risk flag: dispatch `verifier` (a small diff is not a reason to skip it) | `references/verify.md` | Evidence table complete or gaps stated |
| Finalize | Walk REQs; update `docs/PROJECT-MAP.md` (rows touched, new decisions, open items only; bugs found were fixed in the task; missing: create it only when the project's AGENTS.md/CLAUDE.md asks for one); environment facts the user stated (dev-only data, deploy target, CI limits): propose a dated line for the project's AGENTS.md, do not edit it unasked; handoff per `AGENTS.md`, propose commit message (do not commit) | `references/verify.md`, `references/project-map.md` | Report matches what was done; map updated |

**Task list** (several tasks in one prompt, a tasks file, or a long session working down a list): each task is
its own pass, however long the session. Before its first edit, print one line per task:
`T2 | Standard | Risk flag: authorization | write: notes/`. Keep one progress table, `Task | Tier | Risk flag |
Verifier | Status | Proof`, in the report (and `session.md` when the work spans sessions); a flagged row is not
Done until the Verifier column holds the verifier's result.

Other entry points: **bug** (reproduce, failing test, root cause, fix), **refactor**, **investigate**, **test
backfill**, **hunt** (bugs with no symptom yet), **review a diff**, **PR comments**: `references/workflow.md` §Modes and
`references/review.md`. Large work runs the phased path in `references/phases-large.md` with one approval
checkpoint after TRACE.

## 4. Hard gates

<HARD-GATE>
1. **No commit, push, or merge.** The history is the user's; stage intended files and propose a conventional
   message. Creating a feature branch (`git switch -c <type>/<slug>`) is allowed.
2. **Branch guard.** Never edit on `main`, `master`, or `develop`: protected-branch mistakes are hard to undo.
   Branch first, in every repo the scope touches.
3. **No code without a shown brief** (Large: explicit approval; headless: print it before the first edit). Unwritten requirements are the main source of rework.
4. **Coverage (Large).** Every P1 requirement traces to a task with an acceptance criterion before BUILD.
5. **Evidence before done.** A claim counts only with output from this session produced after the last
   relevant edit. "Should work" is a guess. Anything not run goes under "Not verified".
6. **Write scope.** No edits outside it without approval; the boundary is the user's call, not yours.
7. **State integrity (Large).** `state.json` and `session.md` are current at every phase boundary, or a
   resumed session starts from lies.
</HARD-GATE>

## 5. Read-now table

| Condition | File |
|---|---|
| Large task (Standard tasks read only the rows below that match) | `references/workflow.md` |
| Weighing the request, ambiguity, assumptions | `references/challenge.md` |
| UI built or changed | `references/frontend-design.md`, `references/checklists/ui.md`, one `ui-patterns/` file |
| Tables/schema/queries touched; new service | `references/data-modeling.md`; `references/architecture.md` |
| 2+ components, or FE-only/BE-only against the other side | `references/fullstack.md` |
| Writing code | `references/build-protocol.md`, `references/idioms/README.md` |
| Writing code where the repo has no linter config or settled pattern for that area | `references/clean-code-defaults.md` |
| Refactor or cleanup (dead code, duplication, naming) | `references/refactor.md` |
| Migration (schema, data, API, config, dependency) | `plugins/database-migrations/SKILL.md` |
| Choosing a structure or a hard-to-reverse option (ADR) | `references/architecture.md` |
| Lint gate | `references/lint-rules.md` |
| Parallel agents / 3+ modules / multi-repo branch check | `references/build-extras.md` |
| Review a diff, PR comments, REVIEW phase | `references/review.md`, `references/checklists/bugs.md`, `references/checklists/security.md` |
| Writing or judging tests | `references/checklists/testing.md` |
| Large task, or Standard with a risk flag (money, authorization, personal data, migration, contract, concurrency) | `references/test-agent.md` |
| Before saying done | `references/verify.md`, `references/red-flags.md` |
| Large phases, state, ADR/spec templates | `references/phases-large.md`, `references/phase-templates.md`, `references/codebase-map-template.md` |
| HARDEN | `references/harden-checks.md` |
| Written plan with DAG | `references/folded-planning-and-task-breakdown.md` |

Related skills (invoke only when that step needs them): `debugging-and-error-recovery`,
`verification-before-completion`, `fe-visual-loop`, `dispatching-parallel-agents`, `product-thinking`,
`project-discovery`, `ui-craft` (full UI pipeline). Bugs, security and tests: `references/checklists/`.
Plugins under `plugins/`: `tdd-enforcer`, `database-migrations`, `security-audit`, `api-versioning`,
`dependency-audit`, `language-rules`.
