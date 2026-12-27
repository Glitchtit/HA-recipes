"""HA-recipes: every add-on option in config.json is documented in the README."""

from __future__ import annotations

import json
from pathlib import Path

_REPO = Path(__file__).resolve().parents[2]


def test_every_option_is_in_readme():
    schema = json.loads((_REPO / "recipes" / "config.json").read_text())["schema"]
    readme = (_REPO / "README.md").read_text()
    missing = [key for key in schema if f"`{key}`" not in readme]
    assert missing == [], f"options not in README: {missing}"


def test_ai_keys_are_passwords():
    """Supervisor hides password options on the Configuration tab."""
    schema = json.loads((_REPO / "recipes" / "config.json").read_text())["schema"]
    assert schema["gemini_api_key"] == "password?"
    assert schema["claude_api_key"] == "password?"
