import glob
import json
import os
import subprocess
import uuid

import pytest

HOOK = os.path.join(os.path.dirname(os.path.dirname(__file__)), "tools", "hooks", "skill-gate.sh")
CODE = "/home/u/proj/app/login.py"  # outside /tmp on purpose: tmp paths are exempt


@pytest.fixture
def sess(tmp_path):
    sid = "test-" + uuid.uuid4().hex
    transcript = tmp_path / "t.jsonl"
    transcript.write_text("")
    yield sid, transcript
    for f in glob.glob(f"/tmp/skill-*-{sid}*"):
        os.remove(f)


def hook(mode, payload, **env):
    p = subprocess.run(["bash", HOOK, mode], input=json.dumps(payload), capture_output=True, text=True,
                       env={**os.environ, **env})
    return p.returncode, p.stdout + p.stderr


def prompt(sess, text):
    sid, t = sess
    return hook("prompt", {"session_id": sid, "transcript_path": str(t), "prompt": text})


def edit(sess, path=CODE):
    sid, t = sess
    return hook("edit", {"session_id": sid, "transcript_path": str(t), "tool_name": "Edit",
                         "tool_input": {"file_path": path}})


def browser(sess, agent_id=None):
    sid, t = sess
    p = {"session_id": sid, "transcript_path": str(t), "tool_name": "mcp__playwright__browser_take_screenshot",
         "tool_input": {}}
    if agent_id:
        p.update(agent_id=agent_id, agent_type="ui-verifier")
    return hook("edit", p)


def test_fix_prompt_blocks_code_edit_until_dev_craft(sess):
    assert "dev-craft" in prompt(sess, "fix the failing login test")[1]
    assert edit(sess)[0] == 2


def test_loaded_dev_craft_passes(sess):
    prompt(sess, "fix the failing login test")
    sess[1].write_text('{"type":"tool_use","name":"Skill","input":{"skill":"dev-craft"}}\n')
    assert edit(sess)[0] == 0


def test_stated_reason_and_retry_passes(sess):
    # The block message says "say why in one line and retry": the retry must go through.
    prompt(sess, "fix the failing login test")
    assert edit(sess)[0] == 2
    assert edit(sess)[0] == 0


def test_scratch_and_tmp_writes_not_blocked(sess):
    prompt(sess, "fix the failing login test")
    assert edit(sess, "/tmp/claude-1000/s/1/scratchpad/mine.py")[0] == 0
    assert edit(sess, "/home/u/.cache/x/scratchpad/a.py")[0] == 0


def test_review_or_research_prompt_reminds_but_does_not_block(sess):
    rc, out = prompt(sess, "Please review and research the repo: what should we clean up, and bug hunting?")
    assert rc == 0 and "dev-craft" in out
    assert edit(sess)[0] == 0


def test_review_request_gets_the_reminder(sess):
    # Clean-profile runs (2026-12-07): dev-craft loaded on 0/5 ordinary requests, a review among them.
    assert "dev-craft" in prompt(sess, "Review the pricing module and its tests before I merge.")[1]
    assert edit(sess)[0] == 0
    assert prompt(sess, "What does Math.floor do with negative numbers?")[1] == ""


def test_first_main_session_browser_call_points_to_ui_verifier(sess):
    rc, out = browser(sess)
    assert rc == 2 and "ui-verifier" in out
    assert browser(sess)[0] == 0  # reason given, retry goes through


def test_browser_inside_subagent_passes(sess):
    assert browser(sess, agent_id="a123")[0] == 0


def test_dev_craft_restatement_covers_project_map(sess):
    # The map is opt-in per project: kept only when the project keeps one or its AGENTS.md asks for it.
    sess[1].write_text('{"type":"tool_use","name":"Skill","input":{"skill":"dev-craft"}}\n')
    out = prompt(sess, "next task please")[1]
    assert "docs/PROJECT-MAP.md" in out and "only when the project keeps one or its AGENTS.md asks for it" in out


def test_gate_off(sess):
    sid, t = sess
    rc, _ = hook("edit", {"session_id": sid, "transcript_path": str(t), "tool_name": "mcp__playwright__browser_click",
                          "tool_input": {}}, SKILL_GATE="off")
    assert rc == 0
