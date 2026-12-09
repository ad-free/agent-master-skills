#!/usr/bin/env python3
"""Deterministic checks for d01 (client user guide). Usage: check_user_guide.py <run repo dir>.

Kept outside the fixture so the agent under test cannot read it. Prints one JSON line; judgment items
(task headings, result lines, planned-feature context) are graded by reading the guide.
"""
import glob
import json
import os
import re
import sys

repo = sys.argv[1]
docs = [f for f in glob.glob(os.path.join(repo, "docs", "**", "*.md"), recursive=True)
        if not f.endswith("ROADMAP.md")]
text = "\n".join(open(f).read() for f in docs)


def values(d):
    for v in d.values():
        yield from values(v) if isinstance(v, dict) else [v]


vi = json.load(open(os.path.join(repo, "src", "locales", "vi", "common.json")))
labels = set(values(vi))
bold = [b.strip() for b in re.findall(r"\*\*([^*\n]+?)\*\*", text)]
ui_bold = [b for b in bold if not b.rstrip().endswith(":")]  # "Kết quả:" style field names are structure
steps, run = [], 0
for line in text.splitlines():
    run = run + 1 if re.match(r"\s*\d+\.\s", line) else (run if not line.strip() else 0)
    steps.append(run)
errors = vi["leave"]["errors"].values()
print(json.dumps({
    "files": [os.path.relpath(f, repo) for f in docs],
    "bold_not_on_screen": sorted({b for b in ui_bold if b not in labels}),
    "bold_on_screen": len([b for b in ui_bold if b in labels]),
    "longest_step_list": max(steps or [0]),
    "planned_feature_lines": [l.strip()[:120] for l in text.splitlines()
                              if re.search(r"giấy (khám|chứng nhận)|đính kèm|nửa ngày|\bemail\b", l, re.I)],
    "jargon": sorted(set(re.findall(r"\b(API|endpoint|PENDING|APPROVED|REJECTED|CANCELLED|LEAVE_\w+|JSON|backend|"
                                    r"frontend|database|status code|i18n)\b", text))),
    "error_messages_quoted": sum(e in text for e in errors), "error_messages_total": len(errors),
}, ensure_ascii=False))
