"""Sensor platform for the Random Jokes integration."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from homeassistant.components.sensor import SensorEntity, SensorEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util import dt as dt_util

from . import RandomJokesCoordinator
from .const import CONF_LANGUAGE, CONF_LABEL, CONF_PERIOD, DOMAIN


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the Random Jokes sensor from a config entry."""
    coordinator: RandomJokesCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([RandomJokeSensor(coordinator, entry)])


class RandomJokeSensor(CoordinatorEntity[RandomJokesCoordinator], SensorEntity):
    """Sensor holding a random joke as an attribute."""

    _attr_icon = "mdi:emoticon-lol"
    _attr_has_entity_name = True

    def __init__(self, coordinator: RandomJokesCoordinator, entry: ConfigEntry) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator)
        label = entry.data[CONF_LABEL]
        slug = "".join(c if c.isalnum() else "_" for c in label.lower())
        while "__" in slug:
            slug = slug.replace("__", "_")
        slug = slug.strip("_")
        self._attr_translation_key = "random_joke"
        self._attr_has_entity_name = True
        self._attr_name = label
        self._attr_unique_id = f"{entry.entry_id}_random_joke"
        self.entity_id = f"sensor.random_joke_{slug}"
        self._label = label
        self._language = entry.data[CONF_LANGUAGE]
        self._period = entry.data[CONF_PERIOD]
        self._last_update: datetime | None = None
        self._text: str | None = None

    @property
    def native_value(self) -> str | None:
        """State is the last update timestamp, not the joke (256 char limit)."""
        return self._last_update.isoformat() if self._last_update else None

    @property
    def device_class(self):
        """No device class: timestamp handled via extra attributes."""
        return None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Expose joke text and metadata as attributes."""
        attrs: dict[str, Any] = {
            "language": self._language,
            "period": self._period,
            "entry_id": self.coordinator.entry.entry_id,
        }
        if self._text is not None:
            attrs["text"] = self._text
        if self._last_update is not None:
            attrs["last_update"] = self._last_update.isoformat()
        return attrs

    def _handle_coordinator_update(self) -> None:
        """Handle updated data from the coordinator."""
        data = self.coordinator.data or {}
        self._text = data.get("text")
        self._last_update = dt_util.now()
        self.async_write_ha_state()
