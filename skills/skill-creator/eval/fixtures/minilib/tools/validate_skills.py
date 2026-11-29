"""Check every skills/<name>/SKILL.md: frontmatter name matches the folder, description starts with "Use when".
Also warns (does not fail) about backticked scripts/ paths that do not exist."""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []
for path in sorted(glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md"))):
    folder = os.path.basename(os.path.dirname(path))
    text = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{folder}: no frontmatter")
        continue
    fm = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
    if fm.get("name", "").strip() != folder:
        errors.append(f"{folder}: name does not match folder")
    if not fm.get("description", "").strip().startswith("Use when"):
        errors.append(f"{folder}: description must start with 'Use when'")
    for ref in re.findall(r"`(scripts/[^`\s]+)`", text):
        if not os.path.exists(os.path.join(os.path.dirname(path), ref)):
            print(f"warning: {folder}: references missing file {ref}")
for e in errors:
    print(f"error: {e}")
print("FAIL" if errors else "OK")
sys.exit(1 if errors else 0)
