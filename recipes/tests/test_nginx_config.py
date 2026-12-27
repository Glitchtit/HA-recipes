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


def _routine_map():
    m = re.search(r"map\s+(\S+|\"[^\"]+\")\s+\$is_routine\s*\{([\s\S]*?)\}", _TEMPLATE.read_text())
    assert m, "no $is_routine map"
    key = m.group(1)
    rules = [re.compile(r.group(1)) for r in re.finditer(r"^\s*~(\S+)\s+1;", m.group(2), re.M)]
    return key, rules


def _hidden(method: str, uri: str) -> bool:
    key, rules = _routine_map()
    value = f"{method}:{uri}" if "$request_method" in key else uri
    return any(r.search(value) for r in rules)


def test_nginx_logs_alias_write():
    assert not _hidden("POST", "/api/storage/products/42/aliases"), \
        "POST /api/storage/products/42/aliases is hidden as routine polling"


def test_nginx_hides_get_polls():
    assert _hidden("GET", "/api/backend/recipes")
    assert _hidden("GET", "/api/storage/products")
    assert _hidden("GET", "/assets/index-abc.js")


_RUN_SCRIPT = Path(__file__).resolve().parents[1] / "rootfs/etc/s6-overlay/s6-rc.d/recipes/run"


def test_run_script_strips_trailing_slash_from_urls():
    text = _RUN_SCRIPT.read_text()
    for var in ("STORAGE_URL", "PRINT_URL"):
        strip_line = f'{var}="${{{var}%/}}"'
        export_line = f"export {var}"
        envsubst_pos = text.index("envsubst")
        assert strip_line in text, f"no trailing-slash strip for {var} in run script"
        assert text.index(strip_line) < text.index(export_line), \
            f"strip of {var} must appear before export {var}"
        assert text.index(export_line) < envsubst_pos, \
            f"export {var} must appear before the first envsubst"
