"""Actions for the Random Jokes integration."""

from __future__ import annotations

import logging

import voluptuous as vol

from homeassistant.const import ATTR_ENTITY_ID
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import config_validation as cv

from .const import DOMAIN, SERVICE_GET_RANDOM_JOKE

_LOGGER = logging.getLogger(__name__)

GET_RANDOM_JOKE_SCHEMA = vol.Schema(
    {
        vol.Required(ATTR_ENTITY_ID): cv.entity_ids,
    }
)


async def async_setup_services(hass: HomeAssistant) -> None:
    """Set up the Random Jokes actions."""

    async def handle_get_random_joke(call: ServiceCall) -> None:
        """Handle a get_random_joke action call."""
        entity_ids = call.data[ATTR_ENTITY_ID]
        for entity_id in entity_ids:
            domain, _ = entity_id.split(".", 1)
            if domain != "sensor":
                raise HomeAssistantError(
                    f"Entity {entity_id} is not a random_joke sensor"
                )
            state = hass.states.get(entity_id)
            if state is None:
                raise HomeAssistantError(f"Entity {entity_id} not found")
            # Find the coordinator owning this entity via the unique_id match
            entry_id = state.attributes.get("entry_id")
            coordinator = hass.data[DOMAIN].get(entry_id) if entry_id else None
            if coordinator is None:
                raise HomeAssistantError(
                    f"Entity {entity_id} does not belong to the random_jokes integration"
                )
            _LOGGER.info("get_random_joke requested for %s", entity_id)
            await coordinator.async_refresh()

    hass.services.async_register(
        DOMAIN,
        SERVICE_GET_RANDOM_JOKE,
        handle_get_random_joke,
        schema=GET_RANDOM_JOKE_SCHEMA,
    )
