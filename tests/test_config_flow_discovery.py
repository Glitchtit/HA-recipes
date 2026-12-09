"""Setup form: finds the add-on under its store-prefixed slug."""
import asyncio
import importlib.util
import pathlib
import sys
import types

import httpx

_PKG = "ha_recipes_cf"
_DIR = pathlib.Path(__file__).resolve().parents[1] / "custom_components" / "ha_recipes"


def _stub(name, **attrs):
    mod = sys.modules.get(name) or types.ModuleType(name)
    for key, value in attrs.items():
        setattr(mod, key, value)
    sys.modules[name] = mod
    return mod


class _Addons:
    """Supervisor with the add-on installed from the HA-apps store."""

    async def list(self):
        return [
            types.SimpleNamespace(slug="0a9ed235_ha_storage", name="Storage"),
            types.SimpleNamespace(slug="0a9ed235_recipes", name="Recipe"),
        ]

    async def addon_info(self, slug):
        assert slug == "0a9ed235_recipes"
        return types.SimpleNamespace(hostname="0a9ed235-recipes", ip_address=None)


_SUPERVISOR = types.SimpleNamespace(addons=_Addons())


class _ConfigFlow:
    def __init_subclass__(cls, **kwargs):
        pass


_stub("homeassistant")
_stub("homeassistant.util")
_stub("homeassistant.util.ssl", get_default_context=lambda: None)
_stub("homeassistant.components")
_stub("homeassistant.components.hassio", get_supervisor_client=lambda hass: _SUPERVISOR)
_stub("homeassistant.core", HomeAssistant=object)
_stub("homeassistant.helpers")
_stub("homeassistant.helpers.hassio", is_hassio=lambda hass: True)
_stub("homeassistant.config_entries", ConfigFlow=_ConfigFlow)
_stub("homeassistant.data_entry_flow", FlowResult=dict)
_stub("voluptuous", Schema=lambda *a, **k: None, Required=lambda *a, **k: None)

_pkg = types.ModuleType(_PKG)
_pkg.__path__ = [str(_DIR)]
sys.modules[_PKG] = _pkg


def _load(name):
    spec = importlib.util.spec_from_file_location(f"{_PKG}.{name}", _DIR / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


_load("const")
discovery = _load("discovery")
config_flow = _load("config_flow")


class _Recipes:
    """The add-on's own health endpoint (probed over plain HTTP)."""

    def __init__(self, *args, **kwargs):
        pass

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False

    async def get(self, url):
        request = httpx.Request("GET", url)
        if url == "http://0a9ed235-recipes:8100/api/config":
            return httpx.Response(200, request=request, json={})
        return httpx.Response(404, request=request)


def test_form_discovers_prefixed_slug(monkeypatch):
    monkeypatch.setattr(discovery.httpx, "AsyncClient", _Recipes)
    assert asyncio.run(config_flow._discover_addon_url(object())) == "http://0a9ed235-recipes:8100"


def test_default_url_is_store_hostname():
    assert config_flow.DEFAULT_ADDON_URL == "http://0a9ed235-recipes:8100"
