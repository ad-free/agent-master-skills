# agent-master-skills (repo-only)

`AGENTS.md` here is also the user-level policy linked into every project, so repo-only rules live in this file.

Gate: `uv run --no-project --with pyyaml --with pytest sh -c 'python tools/validate_skills.py && python tools/validate_agents.py && python tools/validate_eval_cases.py && pytest -q'`
