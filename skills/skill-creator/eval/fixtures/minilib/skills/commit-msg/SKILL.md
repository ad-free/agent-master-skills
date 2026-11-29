---
name: commit-msg
description: Use when writing a commit message. Produces a conventional commit subject and body.
---

# Commit message

1. Read the staged diff.
2. Write `<type>(<scope>): <summary>` in under 72 characters, then a short body that says why.
3. Run `scripts/lint.sh` on the message before showing it.
