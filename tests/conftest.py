import importlib.util

import pytest


def pytest_configure(config):
    # Without PyYAML the validators fall back to a simple parser that misreads nested frontmatter.
    if importlib.util.find_spec("yaml") is None:
        raise pytest.UsageError(
            "PyYAML is required (CI installs it). Run: uv run --no-project --with pyyaml --with pytest pytest -q"
        )
