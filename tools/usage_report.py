#!/usr/bin/env python3
"""How the skills behave in real sessions, read from Claude Code transcripts (~/.claude/projects).

The usage log counts Skill/Agent calls only; this reads what happens after a skill loads: verifier dispatch,
reference files actually read, browser calls in the main context vs. subagents, sessions that ran out of context.
Run it weekly next to the evals: `python3 tools/usage_report.py [--since YYYY-MM-DD] [--root DIR]`.
"""
import argparse
import collections
import datetime
import glob
import json
import os
import re

SKILL_FILE = re.compile(r"skills/([a-z0-9-]+/[\w./-]+\.(?:md|ya?ml|py|sh))")


def collect(root, since, exclude="agent-master-skills"):
    s = dict(sessions=0, devcraft=0, verifier=0, reviewer=0, ui_verifier=0, browser_main=0, browser_sub=0,
             browser_sessions=0, out_of_context=0, code_edit_sessions=0, code_edits_no_devcraft=0, skills=collections.Counter(), files=collections.Counter())
    for f in glob.glob(os.path.join(root, "*", "**", "*.jsonl"), recursive=True):
        if exclude and exclude in f:
            continue
        sub = os.sep + "subagents" + os.sep in f
        skills, agents, browser, compact, seen, code = set(), set(), 0, False, False, False
        with open(f, errors="ignore") as fh:
            for line in fh:
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                if e.get("timestamp", "") < since:
                    continue
                seen = True
                compact = compact or bool(e.get("isCompactSummary"))
                content = (e.get("message") or {}).get("content")
                for b in content if isinstance(content, list) else []:
                    if not isinstance(b, dict) or b.get("type") != "tool_use":
                        continue
                    name, inp = b.get("name", ""), b.get("input") or {}
                    if name == "Skill":
                        skills.add(inp.get("skill"))
                    elif name in ("Agent", "Task"):
                        agents.add(inp.get("subagent_type"))
                    elif name.startswith("mcp__playwright__"):
                        browser += 1
                    elif name in ("Edit", "Write", "MultiEdit"):
                        fp = str(inp.get("file_path") or "")  # docs and temp files are not code edits
                        code = code or not (fp.endswith(".md") or fp.startswith("/tmp/") or "/scratchpad/" in fp)
                    elif name in ("Read", "Bash"):
                        for m in set(SKILL_FILE.findall(str(inp.get("file_path") or inp.get("command") or ""))):
                            s["files"][m] += 1
        if sub:
            s["browser_sub"] += browser
            continue
        if not seen:
            continue
        s["sessions"] += 1
        s["skills"].update(k for k in skills if k)
        s["browser_main"] += browser
        s["browser_sessions"] += browser > 0
        s["out_of_context"] += compact
        s["code_edit_sessions"] += code
        s["code_edits_no_devcraft"] += code and "dev-craft" not in skills
        if "dev-craft" in skills:
            s["devcraft"] += 1
            s["verifier"] += "verifier" in agents
            s["reviewer"] += any(a and "review" in a.lower() for a in agents)
            s["ui_verifier"] += "ui-verifier" in agents
    return s


def report(s, since):
    dc = s["devcraft"] or 1
    out = [f"# Real-session report since {since}", "",
           f"- Main sessions: {s['sessions']}; ran out of context: {s['out_of_context']}",
           f"- dev-craft sessions: {s['devcraft']}; with verifier: {s['verifier']} ({100 * s['verifier'] // dc}%), "
           f"code-reviewer: {s['reviewer']}, ui-verifier: {s['ui_verifier']}",
           f"- Sessions that edited code: {s['code_edit_sessions']}; without dev-craft: "
           f"{s['code_edits_no_devcraft']} of {s['code_edit_sessions']} (routing misses, any prompt language)",
           f"- Browser calls: main context {s['browser_main']} in {s['browser_sessions']} sessions; "
           f"subagents {s['browser_sub']}",
           "- Skills loaded (sessions): " + ", ".join(f"{k} {v}" for k, v in s["skills"].most_common()),
           "", "## Skill files read (Read or shell)"]
    out += [f"- {v} {k}" for k, v in s["files"].most_common(20)] or ["- none"]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=os.path.expanduser("~/.claude/projects"))
    ap.add_argument("--since", default=(datetime.date.today() - datetime.timedelta(days=30)).isoformat())
    ap.add_argument("--exclude", default="agent-master-skills", help="skip transcript paths containing this")
    a = ap.parse_args()
    print(report(collect(a.root, a.since, a.exclude), a.since))


if __name__ == "__main__":
    main()
