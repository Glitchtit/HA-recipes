"""RecipesClient: scrape waits as long as the add-on; every call passes on its error."""
import asyncio
import importlib.util
import pathlib
import sys
import types

import httpx
import pytest

_ssl = types.ModuleType("homeassistant.util.ssl")
_ssl.get_default_context = lambda: None
for _name in ("homeassistant", "homeassistant.util"):
    sys.modules.setdefault(_name, types.ModuleType(_name))
sys.modules.setdefault("homeassistant.util.ssl", _ssl)

_CLIENT = (
    pathlib.Path(__file__).resolve().parents[1]
    / "custom_components"
    / "ha_recipes"
    / "clients"
    / "recipes.py"
)
_spec = importlib.util.spec_from_file_location("ha_recipes_client", _CLIENT)
recipes = importlib.util.module_from_spec(_spec)
sys.modules["ha_recipes_client"] = recipes
_spec.loader.exec_module(recipes)


class _Client:
    kwargs: dict = {}
    response: httpx.Response

    def __init__(self, *args, **kwargs):
        _Client.kwargs = kwargs

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    async def post(self, url, json=None):
        _Client.response.request = httpx.Request("POST", url)
        return _Client.response

    async def get(self, url):
        _Client.response.request = httpx.Request("GET", url)
        return _Client.response


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(recipes.httpx, "AsyncClient", _Client)
    return recipes.RecipesClient("http://recipes:8100")


def test_scrape_raises_backend_error_text(client):
    _Client.response = httpx.Response(
        500,
        json={"success": False, "error": "No ingredients could be read from the page"},
    )
    with pytest.raises(RuntimeError, match="^No ingredients could be read from the page$"):
        asyncio.run(client.scrape("https://example.com/r"))


def test_scrape_busy_backend_says_so(client):
    _Client.response = httpx.Response(
        409, json={"success": False, "error": "Another operation is in progress"}
    )
    with pytest.raises(RuntimeError, match="Another operation is in progress"):
        asyncio.run(client.scrape("https://example.com/r"))


def test_scrape_non_json_error_still_raises_http_error(client):
    _Client.response = httpx.Response(502, text="<html>Bad Gateway</html>")
    with pytest.raises(httpx.HTTPStatusError):
        asyncio.run(client.scrape("https://example.com/r"))


def test_scrape_waits_as_long_as_the_addon(client):
    _Client.response = httpx.Response(200, json={"success": True, "id": 7, "name": "Soup"})
    assert asyncio.run(client.scrape("https://example.com/r")) == {"id": 7, "name": "Soup"}
    assert _Client.kwargs["timeout"] == 600


def test_list_recipes_raises_backend_error_text(client):
    _Client.response = httpx.Response(500, json={"success": False, "error": "Storage down"})
    with pytest.raises(RuntimeError, match="^Storage down$"):
        asyncio.run(client.list_recipes())


def test_recipe_detail_raises_backend_error_text(client):
    _Client.response = httpx.Response(500, json={"success": False, "error": "Storage down"})
    with pytest.raises(RuntimeError, match="^Storage down$"):
        asyncio.run(client.recipe_detail(3))


def test_list_recipes_non_json_error_still_raises_http_error(client):
    _Client.response = httpx.Response(502, text="<html>Bad Gateway</html>")
    with pytest.raises(httpx.HTTPStatusError):
        asyncio.run(client.list_recipes())
