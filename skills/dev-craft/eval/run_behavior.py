#!/usr/bin/env python3
"""Run one behavior eval case headless, on a fresh git copy of its fixture.

Usage: uv run --no-project --with pyyaml python skills/dev-craft/eval/run_behavior.py \
         <case.yaml> <skill_dir> <label> [--run N] [--budget USD] [--model sonnet] [--out DIR]

The agent is told to follow the skill files in <skill_dir> (so a branch and master copy can be compared); the
Skill tool and all hooks are off for the run. Not sandboxed: the agent runs with bypassPermissions, your real
$HOME, network and MCP servers, so only run cases and skill copies you have read. Writes <out>/<case>/<label>-<N>/ with repo/, events.jsonl,
report.md, tools.txt (every tool call, with subagent types), tests.txt (case tests re-run after) and meta.json
(cost, turns, duration). Grading against the case rubric is done by reading those files (POLICY.md).
"""
import argparse
import json
import os
import shutil
import signal
import subprocess
import sys
import time

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def sh(cmd, cwd, **kw):
    return subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=True, text=True, **kw)


def alive(pid):
    try:
        return open(f"/proc/{pid}/stat").read().rsplit(")", 1)[1].split()[0] != "Z"  # a zombie is already dead
    except OSError:
        return False


def reap(repo):
    """Stop processes left running inside repo. Agents start dev servers in their own session (setsid, background
    Bash), so killing the claude process group misses them."""
    # shortcut: needs /proc (Linux); on macOS this finds nothing, add a psutil/lsof scan if evals run there.
    repo = os.path.realpath(repo)
    pids = []
    for d in os.listdir("/proc") if os.path.isdir("/proc") else []:
        if not d.isdigit() or int(d) == os.getpid():
            continue
        try:
            cwd = os.path.realpath(f"/proc/{d}/cwd")
            cmd = open(f"/proc/{d}/cmdline", "rb").read().replace(b"\0", b" ").decode(errors="replace")
        except OSError:
            continue
        if cwd == repo or cwd.startswith(repo + os.sep) or repo + os.sep in cmd:
            pids.append(int(d))
    for sig in (signal.SIGTERM, signal.SIGKILL):
        for pid in pids:
            try:
                os.kill(pid, sig)
            except OSError:  # gone, or another user's process that only names the path
                pass
        pids = [p for p in pids if alive(p)]
        if not pids:
            break
        time.sleep(2)
    return pids


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case")
    ap.add_argument("skill_dir")
    ap.add_argument("label")
    ap.add_argument("--run", type=int, default=1)
    ap.add_argument("--budget", default="2.5")
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--out", default=os.environ.get("EVAL_OUT", "/tmp/dev-craft-evals"))
    a = ap.parse_args()

    case = yaml.safe_load(open(a.case))
    name = os.path.splitext(os.path.basename(a.case))[0]
    skill_dir = os.path.abspath(a.skill_dir)
    run_dir = os.path.join(a.out, name, f"{a.label}-{a.run}")
    repo = os.path.join(run_dir, "repo")
    if os.path.exists(run_dir):
        sys.exit(f"{run_dir} exists; pick another --run or --out")
    shutil.copytree(os.path.join(ROOT, case["setup"]["fixture"]), repo,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    for cmd in (["git", "init", "-q"], ["git", "add", "-A"],
                ["git", "-c", "user.name=eval", "-c", "user.email=eval@local", "commit", "-qm", "fixture"]):
        sh(cmd, repo, check=True)

    prompt = (f"Follow the {case['skill']} skill for this task. Read {skill_dir}/SKILL.md first, then the files under "
              f"{skill_dir}/references/ that it tells you to read. Other skills it names are at "
              f"{os.path.dirname(skill_dir)}/<name>/SKILL.md; use those copies, not ~/.claude/skills. The Skill "
              f"tool is disabled; read those files instead. {case['input'].get('mode', '')}.\n\nTask: {case['input']['prompt']}")
    # Follow-up prompts continue the same session (--resume), like a user working down a list over many turns.
    followups = case["input"].get("followups") or []
    base = ["--output-format", "stream-json", "--verbose", "--model", a.model, "--max-budget-usd", str(a.budget),
            "--disallowedTools", "Skill", "--permission-mode", "bypassPermissions",
            "--settings", json.dumps({"disableAllHooks": True})]
    if not followups:
        base.append("--no-session-persistence")
    timeout = case.get("execution", {}).get("timeout", 1800)
    out, err, session_id, cost = "", "", None, 0.0
    for i, text in enumerate([prompt] + followups):
        cmd = ["claude", "-p", text] + base + (["--resume", session_id] if i else [])
        # Own process group, killed at the end: servers the agent started must not outlive the run.
        proc = subprocess.Popen(cmd, cwd=repo, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                                start_new_session=True)
        try:
            o, e = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            o, e = proc.communicate()
            e = "timeout " + (e or "")
        finally:
            try:
                os.killpg(proc.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
            reap(repo)
        out, err = out + o, err + (e or "")
        for line in o.splitlines():
            if '"type":"result"' in line.replace(" ", ""):
                try:
                    ev = json.loads(line)
                except ValueError:
                    continue
                # total_cost_usd is the session's running total, so a resumed call already includes earlier ones
                session_id, cost = ev.get("session_id") or session_id, max(cost, ev.get("total_cost_usd") or 0)
        if session_id is None:  # the first call failed; nothing to resume
            break
    open(os.path.join(run_dir, "events.jsonl"), "w").write(out)

    result, tools = {}, []
    for line in out.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "result":
            result = ev
        msg = ev.get("message")  # system events (e.g. permission_denied) carry a plain string here
        for block in (msg.get("content") if isinstance(msg, dict) else None) or []:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                inp = block.get("input") or {}
                where = "sub" if ev.get("parent_tool_use_id") else "main"
                tools.append(f"{where}\t{block.get('name')}\t{inp.get('subagent_type', '')}")
    open(os.path.join(run_dir, "report.md"), "w").write(result.get("result", "") or f"(no result) {err[-2000:]}")
    open(os.path.join(run_dir, "tools.txt"), "w").write("\n".join(tools) + "\n")
    t = sh(case["setup"].get("tests", "true"), repo)
    open(os.path.join(run_dir, "tests.txt"), "w").write(f"exit={t.returncode}\n{(t.stdout + t.stderr)[-3000:]}")
    meta = {k: result.get(k) for k in ("total_cost_usd", "num_turns", "duration_ms", "is_error", "subtype")}
    meta.update(case=name, label=a.label, run=a.run, model=a.model, skill_dir=skill_dir, tests_exit=t.returncode,
                total_cost_usd=round(cost, 4), prompts=1 + len(followups))
    json.dump(meta, open(os.path.join(run_dir, "meta.json"), "w"), indent=1)
    print(json.dumps(meta))


if __name__ == "__main__":
    main()
