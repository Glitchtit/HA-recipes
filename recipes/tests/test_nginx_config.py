"""HA-recipes: nginx.conf.template must not refuse a print request with a photo."""

from __future__ import annotations

import re
from pathlib import Path

_TEMPLATE = Path(__file__).resolve().parents[1] / "nginx.conf.template"

_MULTIPLIERS = {"": 1, "k": 1024, "K": 1024, "m": 1024**2, "M": 1024**2}


def test_nginx_body_limit_allows_print_with_photo():
    # Print sends the stored photo base64-encoded (about 4/3 of its size);
    # HA-print's own nginx accepts 20 MB, so ours must not refuse less.
    text = _TEMPLATE.read_text()
    match = re.search(r"client_max_body_size\s+(\d+)([kKmM]?)\s*;", text)
    assert match is not None, "no client_max_body_size directive in nginx.conf.template"
    limit = int(match.group(1)) * _MULTIPLIERS[match.group(2)]
    assert limit >= 20 * 1024**2, f"client_max_body_size is {limit} bytes, below 20m"
