"""The Random Jokes integration."""

from __future__ import annotations

import json
import logging
import random
from pathlib import Path
from datetime import timedelta
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .const import CONF_LANGUAGE, CONF_LABEL, CONF_PERIOD, DOMAIN, PERIODS, SERVICE_GET_RANDOM_JOKE
from .services import async_setup_services

_LOGGER = logging.getLogger(__name__)

PLATFORMS: list[Platform] = [Platform.SENSOR, Platform.BUTTON]

JOKE_DIR = Path(__file__).parent / "jokes"

def read_jokes_file(path: Path) -> list[str]:
    with path.open(encoding="utf-8") as file:
        return json.load(file)["jokes"]

async def load_jokes(hass: HomeAssistant, language: str) -> list[str]:
    """Load the bundled jokes for a language, falling back to English."""
    path = JOKE_DIR / f"{language}.json"
    if not path.exists():
        path = JOKE_DIR / "en.json"

    return await hass.async_add_executor_job(read_jokes_file, path)


def pick_random_joke(jokes: list[str]) -> str:
    """Pick a random joke from the list."""
    return random.choice(jokes)


class RandomJokesCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Coordinator that periodically picks a random joke."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        """Initialize the coordinator."""
        self.entry = entry
        super().__init__(
            hass,
            _LOGGER,
            name=f"random_jokes_{entry.entry_id}",
            update_interval=timedelta(seconds=PERIODS[entry.data[CONF_PERIOD]]),
        )

    async def _async_setup(self) -> None:
        """Execute asynchronous initialization logic."""
        self._jokes = await load_jokes(self.hass, self.entry.data[CONF_LANGUAGE])

    async def _async_update_data(self) -> dict[str, Any]:
        """Pick a new random joke."""
        joke = await self.hass.async_add_executor_job(pick_random_joke, self._jokes)
        return {"text": joke}


def _slugify(label: str) -> str:
    """Slugify a label for entity ids."""
    slug = "".join(c if c.isalnum() else "_" for c in label.lower())
    while "__" in slug:
        slug = slug.replace("__", "_")
    return slug.strip("_")


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Random Jokes from a config entry."""
    hass.data.setdefault(DOMAIN, {})
    if not hass.services.has_service(DOMAIN, SERVICE_GET_RANDOM_JOKE):
        await async_setup_services(hass)
    coordinator = RandomJokesCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    hass.data[DOMAIN][entry.entry_id] = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id)
    return unload_ok
