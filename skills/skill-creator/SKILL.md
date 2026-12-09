---
name: skill-creator
description: >-
  Use when creating, improving, optimizing, merging or retiring a skill or agent in the agent-master-skills
  library (skills/<name>/SKILL.md, agents/*.md), or adding a plugin under a skill. Starts from evidence, measures
  before and after with eval cases, and records why in docs/SKILL-MAP.md. Project code goes to dev-craft instead.
metadata:
  origin: agent-master-skills
  version: 3.0.0
  domain: tooling
  integrates-with: [lessons, dev-craft]
---

# Skill Creator

Skill and agent work is not project work, so dev-craft's tiers do not fit it, but the same discipline does: know
why you are changing it, prove the change helped, and leave a record the next session can read. A skill edit that
was never measured is a guess that now runs in every session.

## 1. Read the map first

Read `docs/SKILL-MAP.md`: each skill and agent's job, usage, eval cases, its last change and why, the decisions
that must not be undone silently, and the ideas list. Read the target's `SKILL.md` (or `agents/<name>.md`) and its
`eval/` folder. Routing lives in `AGENTS-TOOLS.md` "Skill routing", not in `skills/SHARED.md`.

## 2. Start from evidence

Name the evidence for the change before editing. Good evidence: a session where the skill misbehaved, a failing
or weak eval case, a lesson from `/lessons`, usage counts, or token load. Usage counts per skill:

```bash
jq -r 'select(.tool=="Skill" or .tool=="Agent") | .target' ~/.claude/usage-log.jsonl | sort | uniq -c | sort -rn
```

Slash-command skills (`disable-model-invocation: true`) and skills read from inside other skills do not appear
there, so a zero for them is not proof of disuse. What happens after a skill loads (verifier dispatched,
reference files actually read, browser work in the main context) comes from `python3 tools/usage_report.py`. "This could be clearer" with no evidence goes to the ideas list,
not into the skill.

Evidence from one project shows a problem, not yet the fix. Before editing, say what the change does in a repo
the user does not own (team, client, open source), on another stack, and in a non-web project. A rule that is
only right for the project it came from belongs in that project's `AGENTS.md`, not in the skill.

## 3. Make a case that fails first

Behavior changes need an eval case in `skills/<name>/eval/cases/` that shows the failure (format and runner:
`skills/dev-craft/eval/POLICY.md`, `run_behavior.py`). Write it before the edit and run it on the master copy
(`~/.local/share/agent-master-skills-live/skills/<name>`) so the "before" arm proves the case can tell the two
apart. Wording, description or trigger changes with no behavior change need no new case; say so.

## 4. Smallest edit

- Change only what the evidence points at. Keep the frontmatter to fields Claude Code reads (`name`,
  `description`, and the optional ones `tools/validate_skills.py` allows; everything else goes under `metadata`).
- The description is the trigger: start with "Use when", say what it does and what it is not for.
- Keep `SKILL.md` short (under ~500 lines); move templates and long checklists to `references/`, code to `scripts/`.
- A new, renamed or retired skill updates the routing row in `AGENTS-TOOLS.md`, `plugin.yaml`, the README table
  and the map. Retiring moves it to `skills/_archive/`; it is never deleted.
- Agents: frontmatter follows Claude Code's subagent schema; `tools/validate_agents.py` checks it. A new agent
  is also listed in `.claude-plugin/plugin.json`.

## 5. Prove it

Run after the last edit and show the output:

1. The repo gate (the `Gate:` line in `CLAUDE.md`): validators plus tests.
2. The case(s) on the branch copy ("after"), with the before/after counts and cost from POLICY.md. The held-out
   cases run only at the weekly or release check.
3. For dev-craft, `bash skills/dev-craft/eval/measure-load.sh`; for other skills, the `SKILL.md` word count
   before and after when size was the point.

If a check could not run (no budget, a needed browser), say which one and why. Do not report "improved" without
the before and after counts.

## 6. Record it

Update `docs/SKILL-MAP.md` in the same change: the row (uses, cases, last change), a dated line under Decisions
for any choice a later session might undo, and anything you noticed but did not fix under Ideas, with its
evidence. Leave other skills alone, even ones with obvious problems: those are ideas, not part of this change.

## Plugins under a skill

Optional capabilities live in `skills/<parent>/plugins/<name>/SKILL.md` with `plugin-for: <parent>` and
`phase: <phase>` under `metadata`; the parent's text points to them. See `skills/PLUGIN-SYSTEM.md`.
