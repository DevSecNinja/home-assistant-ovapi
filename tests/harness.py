"""HA test helpers from whichever fixture package the active profile installs.

The development profile uses Home Assistant's own ``pytest-homeassistant``.
It has no release for the declared HA 2026.10.0 minimum, so the ``minimum``
profile keeps the frozen ``pytest-homeassistant-custom-component`` release
that pins exactly that version. Both expose the same helpers.
"""

try:
    from pytest_homeassistant.common import MockConfigEntry, async_fire_time_changed
    from pytest_homeassistant.test_util.aiohttp import AiohttpClientMockResponse
except ModuleNotFoundError:
    from pytest_homeassistant_custom_component.common import (
        MockConfigEntry,
        async_fire_time_changed,
    )
    from pytest_homeassistant_custom_component.test_util.aiohttp import (
        AiohttpClientMockResponse,
    )

__all__ = ["AiohttpClientMockResponse", "MockConfigEntry", "async_fire_time_changed"]
