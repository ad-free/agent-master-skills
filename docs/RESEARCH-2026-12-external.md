# External research, 2026-12-07

What the official docs and the most-used public skill repos do that this library does not. Each row says what it
means here and how to prove a change. Nothing below is applied yet; `skill-creator` rules apply (case first,
before and after). Sources at the end.

Repos read (stars from the GitHub API on 2026-12-07): mattpocock/skills 342k, obra/superpowers 334k,
anthropics/skills 205k, addyosmani/agent-skills 123k.

## Findings, by expected value

| # | Finding (source) | Here | Proposed change | Proof |
|---|---|---|---|---|
| 1 | A per-repo **setup skill**, run once by the user, explores the repo, proposes answers and writes the project's config that the other skills read (mattpocock `setup-matt-pocock-skills`, `disable-model-invocation: true`). | Project facts arrive piecemeal: gate, environment facts, project-map opt-in, task backlog location, locales and roles. Two fixes on 2026-12-06 were fitted to one project because there was no place for them. | One user-invoked `/setup-project` built from `dev-craft/references/project-agents-template.md`: explore, propose, confirm, write an "Agent skills" block in the project's AGENTS.md. Skills read that block; library defaults stay neutral. | Case: repo without AGENTS.md → block proposed, nothing written without approval (t13 already checks half). |
| 2 | Subagents get skills through the `skills:` frontmatter field (full text preloaded); listing `Skill` in `tools` is not the way (Claude Code docs). | `code-reviewer` has only Read, Grep, Glob and never names `code-review-and-quality`, so it cannot load the skill written "for reviewer agents". Its body is a second copy of the same method (2 sources, will drift). No agent uses `skills:`. | Make the skill the single source: `skills: [code-review-and-quality]` on `code-reviewer`, cut the duplicated sections from the agent body. Check verifier ↔ `test-agent.md` and ui-verifier ↔ `fe-visual-loop` the same way. | Existing review case before/after; agent file size before/after. |
| 3 | A skill with `context: fork` + `agent:` always runs in a subagent (Claude Code docs). | 612 browser calls in the main context, 0 ui-verifier dispatches; fixed on 2026-12-06 with a hook block (unproven in real use). | A small `ui-check` skill, `context: fork`, `agent: ui-verifier`: invoking it cannot run in the main context. Keep the hook as the backstop. Note: a fork sees no conversation history, so the skill must ask for run command, routes and reference as arguments. | t15 (ui-verifier dispatch) before/after; `usage_report.py` browser main vs. subagent after a week. |
| 4 | `claude plugin eval` (installed: v2.1.337 has it): cases under `evals/`, sandboxed temp home, 3 runs per arm with and without the plugin, deterministic graders (`tool_used`, `tool_order`, `file_exists`, `regex`) and an `llm` judge with 2-of-3 votes, `--max-cost-usd`, HTML report. | `run_behavior.py` runs unsandboxed with the real `$HOME` and MCP servers, 1 before / 2 after, graded by hand. | Write new cases in the built-in format first (`tool_used: Agent` + `input_match` for verifier dispatch; `file_exists` for the map cases). Keep `run_behavior.py` for master-vs-branch comparisons and multi-prompt cases: the built-in baseline arm is "no plugin", not "master", and it documents only transcript resume for multi-turn. | Port t17, t20 and t21; compare scores and cost with the hand-graded runs. |
| 5 | Wording tests need a **no-guidance control and 5+ reps**: "If the control doesn't exhibit the failure, there is nothing to fix"; "single samples lie"; variance is a metric (superpowers `writing-skills`). Test on every model in use (Anthropic best practices: Haiku, Sonnet, Opus). | d01 and s02 (2026-12-06) passed on master: nothing to fix, found only after building the case. Evals run 1 before / 2 after, Sonnet only; real sessions run Opus. | POLICY.md: a new case first runs the control; stop if it passes. Wording changes get 5 reps per arm. One weekly run on the model actually used. | Cost per round recorded in `load-budget.md`. |
| 6 | **Match the form to the failure**: an omitted element needs a required slot in the template the agent fills in, not a prose reminder; a skipped rule needs a prohibition plus red flags; "no nuance clauses" (superpowers). | Matches local results: the Verifier column in the progress table worked; the prose "offer it once" clause scored 0/2. | When a rule is being skipped, classify the failure before wording the fix; put required outputs as slots in the handoff/report template. Add to `skill-creator` §4 once a case shows it. | Micro-test: slot vs. prose on the same rule, 5 reps each. |
| 7 | References **one level deep**; a table of contents in reference files over 100 lines; "bundled files that are never accessed" are unnecessary or poorly signalled; a file Claude keeps re-reading belongs in SKILL.md (Anthropic best practices). Top repos keep skills self-contained: 3-20 KB per SKILL.md, few reference files. | dev-craft: 27 reference files, 10 of them link on to other references (`phases-large.md` → 17, `workflow.md` → 15); 22 reference or plugin files over 100 lines have no contents list. Real sessions read 2 reference files, twice each, in 45 dev-craft sessions. | Two options, the owner's call because it reverses part of the 2026-11-12 consolidation: (a) flatten: every reference linked from SKILL.md only, cross-links removed, contents lists added; (b) split rarely-used modes (review, refactor, migration, hunt) back into small skills with their own descriptions, as the top repos do. | `usage_report.py` reference reads before/after; held-out cases must not drop. |
| 8 | A skill can inject command output into its own text at load with `` !`cmd` `` (Claude Code docs). A failing command aborts the load, so use `\|\| true`; `disableSkillShellExecution` turns it off. | dev-craft's Frame step depends on the agent choosing to read the project map, the gate line and the stack. | Inject at load: branch, the `Gate:` line, whether `docs/PROJECT-MAP.md` exists, detected stack with the names of the matching idiom files. Small script under `skills/dev-craft/scripts/`. | t16 R1 (map read first) and t21 R1 (stack from the repo), before/after; load measured. |
| 9 | Descriptions: "what it does and when", third person, key terms, ≤ 1,024 chars (Anthropic). superpowers adds: only *when*, never the workflow, "because an agent that reads a workflow summary follows it instead of reading the skill". Anthropic's skill-creator ships a trigger optimizer: 20 realistic should / should-not queries with near-misses. | `fe-visual-loop` (78 words), `verification-before-completion` and `skill-creator` describe their whole workflow in the description. Only dev-craft has trigger tests (`eval/trigger/`). | Trigger sets for the skills that compete (dev-craft vs. debugging vs. fe-visual-loop vs. ui-craft), then shorten the three workflow-style descriptions and compare. | Trigger accuracy before/after on the 20-query sets. |
| 10 | Plugins can ship hooks (`hooks/hooks.json`; superpowers injects its bootstrap skill at SessionStart this way). | `stop-gate.sh` and `skill-gate.sh` are manual README installs; the plugin has no `hooks/`. Another machine or user gets the skills without the gates that make them work. | Ship both in the plugin. Check first: plugin hooks run for every project the plugin is enabled in, so the gates must stay no-ops without a `Gate:` line or a matched route (they are today). | Install the plugin in a clean profile; `tests/test_skill_gate.py`, `test_stop_gate.py`. |
| 11 | The skill listing has a budget (1% of the context window by default); when it overflows, descriptions of the **least-invoked skills are dropped first**, and a skill without a description rarely triggers. Settings: `skillListingBudgetFraction`, `skillOverrides` with `"name-only"` (Claude Code docs, skills page, via summary). | ~75 skills are listed in a session; five already appear with no description. The Figma plugin contributes ~20 long descriptions for 5 calls in 7 weeks. The library's zero-use skills are next in line to lose theirs. | Outside this repo: set unused plugin skills to name-only or disable the plugin per project. In the repo: nothing, but keep descriptions short. | `claude --debug` shows the overflow warning before/after. |
| 12 | Subagents can keep their own memory per project (`memory: project`). | Project-specific lessons have no home except the shared skill, which is how one project's habits leak into the library. | `memory: project` on verifier and code-reviewer: what they learn about a project stays in that project. | Observe two weeks; no eval. |

## Status after the first pass (2026-12-07)

- #1 setup skill: **not built.** The control passed 2/2 (case t22): dev-craft with its AGENTS.md template already
  does it. Added a routing row and widened the template's trigger line instead.
- #2 `skills:` preload for code-reviewer: **not a one-line change.** The skill assumes a shell the agent does not
  have and is twice the agent's size. Description corrected; the choice (leave, retire, rewrite) is with the owner.
- #4 `claude plugin eval`: **running.** `evals/` holds `node-stack` and ten real-behaviour trigger cases. First
  result: in a clean profile dev-craft loads only when named (0/15 ordinary requests across Sonnet and Opus).
- #10 hooks in the plugin: `hooks/hooks.json` added for the prompt reminder; ordinary requests that load dev-craft
  went from 0/10 to 7/10 with it, quiet cases stayed 8/8 (Sonnet, 2 runs each).
- #5 eval method: **done** in `skills/dev-craft/eval/POLICY.md` (control first, two runs must agree, weekly run on
  the model in real use).
- #3, #8, #12: not started, on purpose. #3 duplicates the hook block that has no real-use data yet; #8 can abort
  the load of the most-used skill and is Claude Code-only; #12 gives a read-only reviewer write tools.

## Not adopted, and why

- **superpowers' "1% chance → you MUST invoke the skill" bootstrap.** Routing is not failing here: 0 of 36
  code-editing sessions ran without dev-craft. Adding pressure wording to a non-problem costs tokens every session.
- **mattpocock's "small skills, no owned process".** dev-craft owns the process on purpose and is used in 45 of 48
  sessions; the open question is only where its rarely-read parts live (#7).
- **Gerund names** (Anthropic recommends `processing-pdfs`). Renaming 19 skills breaks routes, hooks and habits for
  no measured gain.

## Sources

- Anthropic, Skill authoring best practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Anthropic, Equipping agents for the real world with Agent Skills: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Claude Code docs: skills https://code.claude.com/docs/en/skills , subagents https://code.claude.com/docs/en/sub-agents ,
  hooks https://code.claude.com/docs/en/hooks , plugin evals https://code.claude.com/docs/en/plugin-evals
- https://github.com/obra/superpowers (`skills/writing-skills`, `skills/using-superpowers`, `hooks/session-start`)
- https://github.com/mattpocock/skills (`skills/engineering/setup-matt-pocock-skills`, README)
- https://github.com/anthropics/skills (`skills/skill-creator`)
- https://github.com/addyosmani/agent-skills (structure only)
