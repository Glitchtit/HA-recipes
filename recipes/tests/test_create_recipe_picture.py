"""Setting the picture link (WRE-622): the recipe is already saved by then, so a
Storage failure on that last PUT must not turn the whole import into a failure —
a retry would save a second copy. The failure is logged and reported as success."""
from __future__ import annotations

import logging

import backend  # noqa: E402 — conftest stubs SDKs before this import


def test_scrape_reports_saved_recipe_when_picture_link_fails(monkeypatch, caplog):
    def fake_post(path, data=None, **kw):
        return {"id": 7} if path == "recipes" else {}

    def fake_put(path, data=None, **kw):
        raise RuntimeError("Storage: HTTP 502 Bad Gateway")

    monkeypatch.setattr(backend, "_api_post", fake_post)
    monkeypatch.setattr(backend, "_api_put", fake_put)
    monkeypatch.setattr(backend, "_upload_recipe_image", lambda rid, url: "recipe_7_x.jpg")
    data = {"name": "Pulla", "ingredients": [{"name": "maito", "raw": "2 dl maitoa"}],
            "instructions": ["Mix"], "image_url": "http://img/x.jpg", "source_url": "http://x"}
    res = [{"product_id": 1, "unit_id": 2, "amount": 2}]

    with caplog.at_level(logging.WARNING):
        out = backend._create_recipe(data, res)

    assert out["recipe_id"] == 7
    assert out["name"] == "Pulla"
    assert out["skipped"] == []

    warnings = [r.getMessage() for r in caplog.records if r.levelno == logging.WARNING]
    assert len(warnings) == 1
    assert "recipe 7" in warnings[0]
    assert "HTTP 502 Bad Gateway" in warnings[0]