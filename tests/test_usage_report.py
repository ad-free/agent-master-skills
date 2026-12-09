import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "tools"))
from usage_report import collect, report  # noqa: E402


def tool(name, **inp):
    return {"timestamp": "2026-12-01T00:00:00Z", "type": "assistant",
            "message": {"content": [{"type": "tool_use", "name": name, "input": inp}]}}


def write(path, events):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(json.dumps(e) for e in events) + "\n")


def test_collect(tmp_path):
    proj = tmp_path / "-home-u-projects-shop"
    write(proj / "s1.jsonl", [
        tool("Skill", skill="dev-craft"),
        tool("Bash", command="cat ~/.claude/skills/dev-craft/references/test-agent.md"),
        tool("Read", file_path="/x/skills/dev-craft/references/verify.md"),
        tool("mcp__playwright__browser_take_screenshot"),
        tool("Agent", subagent_type="verifier"),
        {"timestamp": "2026-12-01T01:00:00Z", "isCompactSummary": True},
    ])
    write(proj / "s2.jsonl", [tool("Skill", skill="dev-craft"), tool("mcp__playwright__browser_click"),
                              tool("Edit", file_path="/p/app/login.py")])
    write(proj / "s3.jsonl", [tool("Write", file_path="/p/app/pay.ts")])   # code edit, no dev-craft
    write(proj / "s4.jsonl", [tool("Edit", file_path="/p/docs/guide.md"), tool("Write", file_path="/tmp/x.py")])
    write(proj / "s1" / "subagents" / "agent-a.jsonl", [tool("mcp__playwright__browser_navigate")] * 3)
    write(proj / "old.jsonl", [dict(tool("Skill", skill="ui-craft"), timestamp="2026-01-01T00:00:00Z")])
    write(tmp_path / "-home-u-projects-agent-master-skills" / "x.jsonl", [tool("Skill", skill="skill-creator")])

    s = collect(str(tmp_path), "2026-11-01")
    assert (s["sessions"], s["devcraft"], s["verifier"], s["ui_verifier"]) == (4, 2, 1, 0)
    assert (s["code_edit_sessions"], s["code_edits_no_devcraft"]) == (2, 1)
    assert (s["browser_main"], s["browser_sessions"], s["browser_sub"], s["out_of_context"]) == (2, 2, 3, 1)
    assert s["files"] == {"dev-craft/references/test-agent.md": 1, "dev-craft/references/verify.md": 1}
    assert dict(s["skills"]) == {"dev-craft": 2}
    out = report(s, "2026-11-01")
    assert "with verifier: 1 (50%)" in out and "without dev-craft: 1 of 2" in out
