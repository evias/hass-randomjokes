"""Button platform for the Random Jokes integration."""

from __future__ import annotations

from homeassistant.components.button import ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.helpers import entity_platform
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import RandomJokesCoordinator
from .const import DOMAIN

SERVICE_GET_RANDOM_JOKE = "get_random_joke"


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the Random Jokes button from a config entry."""
    coordinator: RandomJokesCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([RandomJokeButton(coordinator, entry)])


class RandomJokeButton(ButtonEntity):
    """Button that triggers a new random joke on demand."""

    _attr_icon = "mdi:dice-multiple"
    _attr_has_entity_name = True

    def __init__(self, coordinator: RandomJokesCoordinator, entry: ConfigEntry) -> None:
        """Initialize the button."""
        self.coordinator = coordinator
        self._entry = entry
        label = entry.data["label"]
        slug = "".join(c if c.isalnum() else "_" for c in label.lower())
        while "__" in slug:
            slug = slug.replace("__", "_")
        slug = slug.strip("_")
        self._attr_name = f"{label} New Joke"
        self._attr_unique_id = f"{entry.entry_id}_new_joke"
        self.entity_id = f"button.random_joke_{slug}_new_joke"

    async def async_press(self) -> None:
        """Request a new joke from the coordinator."""
        await self.coordinator.async_refresh()
