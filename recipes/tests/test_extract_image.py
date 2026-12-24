"""Finding the recipe picture (WRE-1037): a page may nest its Recipe data — inside
"@graph", later in a list, or with "@type" as a list — so the picture must be found
wherever the servings are found, not only in the first plain top-level Recipe."""
from __future__ import annotations

import json
import re

import pytest

import backend  # noqa: E402 — conftest stubs SDKs before this import


class _Soup:
    """conftest stubs bs4 with an empty class, so tests that read HTML supply their
    own (see test_import_pipeline.py). _extract_image_url uses the soup only for the
    og:image meta tag."""

    def __init__(self, html, _parser):
        self.html = html

    def find(self, name, property=None):
        if name != "meta" or property != "og:image":
            return None
        for tag in re.findall(r"<meta\b[^>]*>", self.html):
            if 'property="og:image"' in tag:
                content = re.search(r'content="([^"]*)"', tag)
                if content:
                    return {"content": content.group(1)}
        return None


@pytest.fixture(autouse=True)
def real_soup(monkeypatch):
    monkeypatch.setattr(backend, "BeautifulSoup", _Soup)


@pytest.mark.parametrize("ld", [
    {"@graph": [{"@type": "WebPage"}, {"@type": "Recipe", "name": "L", "image": "https://example.com/a.jpg"}]},
    [{"@type": "Organization"}, {"@type": "Recipe", "name": "L", "image": "https://example.com/a.jpg"}],
    {"@type": ["Recipe"], "name": "L", "image": "https://example.com/a.jpg"},
])
def test_picture_found_wherever_servings_are_found(ld):
    html = f'<script type="application/ld+json">{json.dumps(ld)}</script>'
    assert backend._find_jsonld_recipe(html)
    assert backend._extract_image_url("https://example.com/r", html) == "https://example.com/a.jpg"


def test_a_list_image_dict_gives_its_url_joined_with_the_page_url():
    ld = {"@type": "Recipe", "name": "L", "image": [{"url": "/b.jpg"}]}
    html = f'<script type="application/ld+json">{json.dumps(ld)}</script>'
    assert backend._extract_image_url("https://example.com/r", html) == "https://example.com/b.jpg"


def test_og_image_wins_over_the_jsonld_recipe_image():
    ld = {"@type": "Recipe", "name": "L", "image": "https://example.com/a.jpg"}
    html = (
        '<meta property="og:image" content="https://example.com/og.jpg">'
        f'<script type="application/ld+json">{json.dumps(ld)}</script>'
    )
    assert backend._extract_image_url("https://example.com/r", html) == "https://example.com/og.jpg"