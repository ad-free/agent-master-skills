#!/usr/bin/env bash
# Skill routing gate. Routes live in skill-routes.tsv (regex<TAB>skill).
# prompt mode: match the prompt, remember the required skills for the session, remind the agent.
# edit mode: block a code edit while a required skill is not loaded, and the main session's first browser call
# (screenshots belong in the ui-verifier agent). Each blocks once per session: a stated reason and a retry go through.
d="$(dirname "$0")"; in=$(cat)
mode="${SKILL_GATE:-block}"; [ "$mode" = off ] && exit 0  # SKILL_GATE=off|warn|block
sid=$(jq -r '.session_id // "x"' <<<"$in"); req="/tmp/skill-req-$sid"; cnt="/tmp/skill-blocks-$sid"
if [ "$1" = prompt ]; then
  p=$(jq -r '.prompt // ""' <<<"$in")
  need=$(while IFS=$'\t' read -r re sk; do grep -qiE "$re" <<<"$p" && echo "$sk"; done < "$d/skill-routes.tsv" | sort -u)
  # Long sessions load dev-craft once and drift (no risk flags, no verifier 2,000+ events later): once it is
  # loaded, restate its task-list rules on every prompt, including follow-ups that match no route.
  dc="/tmp/skill-devcraft-$sid"
  [ -f "$dc" ] || { grep -q '"skill":"dev-craft"' "$(jq -r '.transcript_path // ""' <<<"$in")" 2>/dev/null && : > "$dc"; }
  [ -f "$dc" ] && echo "DEV-CRAFT (loaded earlier in this session, still in force): before a new task's first edit, one line 'T<n> | tier | Risk flag: ... | write: ...'; keep the progress table Task | Tier | Risk flag | Verifier | Status | Proof; a flagged task is not Done until the verifier agent's result is in its row; bugs found inside the write scope are fixed in the task; Finalize updates docs/PROJECT-MAP.md only when the project keeps one or its AGENTS.md asks for it."
  [ -z "$need" ] && exit 0
  # Review, research or explain requests get the reminder but no edit block (they rarely change project code).
  grep -qiE '\b(review|research|audit|explain)\b' <<<"$p" || { { cat "$req" 2>/dev/null; echo "$need"; } | sort -u > "$req.n" && mv "$req.n" "$req"; }
  echo "SKILL ROUTING (forced eval): before any action, write one line per candidate skill: '<skill>: YES|NO - reason'. Candidates: $(tr '\n' ' ' <<<"$need")plus any other listed skill that fits. Then invoke every YES with the Skill tool, before replying or editing. Subagents ignore this."
  exit 0
fi
if [[ "$(jq -r '.tool_name // ""' <<<"$in")" == mcp__playwright__* ]]; then
  # 612 browser calls in 14 sessions, all in the main context; ui-verifier was never dispatched (2026-10-18..12-06).
  [ -n "$(jq -r '.agent_id // ""' <<<"$in")" ] && exit 0
  b="/tmp/skill-browser-$sid"; [ -f "$b" ] && exit 0; : > "$b"
  msg="browser checks (screenshots, clicking through pages) go to the ui-verifier agent so screenshots stay out of this context: give it the run command, routes, what to check and the reference. Drive the browser here only when the user asked for it or for one quick look; then say why in one line and retry."
  [ "$mode" = warn ] && { echo "WARN: $msg" >&2; exit 0; }
  echo "BLOCKED once: $msg" >&2; exit 2
fi
fp=$(jq -r '.tool_input.file_path // ""' <<<"$in")
case "$fp" in *.md|*/docs/*|*/.claude/*|*/memory/*|/tmp/*|*/scratchpad/*) exit 0;; esac
[ -s "$req" ] || exit 0
tp=$(jq -r '.transcript_path // ""' <<<"$in")
miss=$(while read -r sk; do grep -q "\"skill\":\"$sk\"" "$tp" 2>/dev/null || echo "$sk"; done < "$req")
[ -z "$miss" ] && exit 0
n=$(cat "$cnt" 2>/dev/null || echo 0); [ "$n" -ge 1 ] && exit 0; echo $((n+1)) > "$cnt"
[ "$mode" = warn ] && { echo "WARN: required skills not loaded: $(tr '\n' ' ' <<<"$miss")" >&2; exit 0; }
echo "BLOCKED: required skills not loaded: $(tr '\n' ' ' <<<"$miss"). Invoke them with the Skill tool and follow them (Task Brief, failing test first). If one is irrelevant, say why in one line and retry." >&2
exit 2
