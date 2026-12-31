"""Config flow for the Random Jokes integration."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.data_entry_flow import FlowResult

from .const import CONF_LABEL, CONF_LANGUAGE, CONF_PERIOD, DOMAIN, LANGUAGES, PERIODS


class RandomJokesConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Random Jokes."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Handle the initial step."""
        errors: dict[str, str] = {}

        if user_input is not None:
            label = user_input[CONF_LABEL].strip()
            self._async_abort_entries_match({CONF_LABEL: label})
            return self.async_create_entry(
                title=label,
                data={
                    CONF_LABEL: label,
                    CONF_LANGUAGE: user_input[CONF_LANGUAGE],
                    CONF_PERIOD: user_input[CONF_PERIOD],
                },
            )

        schema = vol.Schema(
            {
                vol.Required(CONF_LABEL, default="Random Jokes"): str,
                vol.Required(CONF_LANGUAGE, default="en"): vol.In(LANGUAGES),
                vol.Required(CONF_PERIOD, default="daily"): vol.In(list(PERIODS)),
            }
        )
        return self.async_show_form(step_id="user", data_schema=schema, errors=errors)

    @staticmethod
    @callback
    def async_get_options_flow(
        config_entry: config_entries.ConfigEntry,
    ) -> RandomJokesOptionsFlow:
        """Get the options flow for this handler."""
        return RandomJokesOptionsFlow(config_entry)


class RandomJokesOptionsFlow(config_entries.OptionsFlow):
    """Handle options for Random Jokes entries."""

    def __init__(self, config_entry: config_entries.ConfigEntry) -> None:
        """Initialize options flow."""
        self.config_entry = config_entry

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Manage the options."""
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        schema = vol.Schema(
            {
                vol.Required(
                    CONF_LANGUAGE,
                    default=self.config_entry.data.get(CONF_LANGUAGE, "en"),
                ): vol.In(LANGUAGES),
                vol.Required(
                    CONF_PERIOD,
                    default=self.config_entry.data.get(CONF_PERIOD, "daily"),
                ): vol.In(list(PERIODS)),
            }
        )
        return self.async_show_form(step_id="init", data_schema=schema)
