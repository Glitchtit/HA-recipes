"""Discover sibling add-on URLs via the Supervisor."""
from __future__ import annotations

import logging
import re
from typing import Iterable

import httpx
from homeassistant.components.hassio import get_supervisor_client
from homeassistant.core import HomeAssistant
from homeassistant.helpers.hassio import is_hassio
from homeassistant.util.ssl import get_default_context

logger = logging.getLogger(__name__)


async def discover_addon_url(
    hass: HomeAssistant,
    *,
    slug_patterns: Iterable[str],
    port: int,
    health_path: str = "/api/health",
) -> str | None:
    """Find a running add-on whose slug matches any of `slug_patterns` (case-insensitive).

    Returns `http://<hostname>:<port>` if found, else None.
    """
    if not is_hassio(hass):
        logger.debug("Not a Supervisor install; skipping discovery")
        return None
    # HA's own Supervisor client: calling http://supervisor with SUPERVISOR_TOKEN
    # from Core is deprecated and stops working in HA 2027.6.
    try:
        client = get_supervisor_client(hass)
        addons = await client.addons.list()
    except Exception as exc:  # noqa: BLE001
        logger.debug("List add-ons failed: %s", exc)
        return None

    patterns = [re.compile(p, re.IGNORECASE) for p in slug_patterns]
    for addon in addons:
        if any(p.search(addon.slug) or p.search(addon.name) for p in patterns):
            try:
                info = await client.addons.addon_info(addon.slug)
            except Exception:  # noqa: BLE001
                continue
            host = info.hostname or (str(info.ip_address) if info.ip_address else None)
            if not host:
                continue
            url = f"http://{host}:{port}"
            # Verify with a quick health probe, but don't fail discovery if 404
            try:
                async with httpx.AsyncClient(verify=get_default_context(), timeout=3) as http:
                    r = await http.get(f"{url}{health_path}")
                    if r.status_code < 500:
                        return url
            except Exception:  # noqa: BLE001
                pass
            return url
    return None
