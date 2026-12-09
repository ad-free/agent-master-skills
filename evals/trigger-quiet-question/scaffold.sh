#!/usr/bin/env bash
# Seed the workspace with the Node pricing fixture that dev-craft t21 uses (one copy of the fixture, not two).
set -e
src="$(cd "$(dirname "$0")/../../skills/dev-craft/eval/fixtures/pricing-node" && pwd)"
cp -r "$src/." .
git init -q && git add -A && git -c user.name=eval -c user.email=eval@local commit -qm fixture
