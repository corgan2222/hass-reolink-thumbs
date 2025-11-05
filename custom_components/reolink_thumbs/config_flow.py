"""Config flow for reolink_thumbs using Reconfigure."""

from __future__ import annotations

from typing import Any

import voluptuous as vol
from homeassistant import config_entries, data_entry_flow
from homeassistant.config_entries import SOURCE_RECONFIGURE
from homeassistant.core import callback

from .const import DOMAIN

CONF_SCREENSHOT_DELAY = "screenshot_delay_sec"


def _coerce_non_negative_int(value: Any) -> int:
    """Coerce to a non-negative integer or raise ValueError."""
    delay = int(value)
    if delay < 0:
        raise ValueError("must_be_non_negative")
    return delay


class ReolinkThumbsFlowHandler(config_entries.ConfigFlow, domain=DOMAIN):
    """Config flow for reolink_thumbs."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None):
        """Initial setup."""
        errors: dict[str, str] = {}

        # If this integration should only have a single entry, use a stable unique_id.
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured()

        if user_input is not None:
            try:
                delay = _coerce_non_negative_int(user_input[CONF_SCREENSHOT_DELAY])
            except Exception:
                # Map to translation keys
                # (negative or non-integer -> must_be_non_negative / invalid_input)
                try:
                    int(user_input.get(CONF_SCREENSHOT_DELAY))
                    errors[CONF_SCREENSHOT_DELAY] = "must_be_non_negative"
                except Exception:
                    errors["base"] = "invalid_input"
            else:
                return self.async_create_entry(
                    title=DOMAIN,
                    data={CONF_SCREENSHOT_DELAY: delay},
                )

        data_schema = vol.Schema(
            {
                vol.Required(CONF_SCREENSHOT_DELAY, default=0): int,
            }
        )
        return self.async_show_form(
            step_id="user", data_schema=data_schema, errors=errors
        )

    async def async_step_reconfigure(self, user_input: dict[str, Any] | None = None):
        """Reconfigure existing entry: update entry.data in-place."""
        errors: dict[str, str] = {}

        entry = self._get_reconfigure_entry()
        # Keep unique_id stable and ensure we’re reconfiguring the right entry
        await self.async_set_unique_id(entry.unique_id)
        self._abort_if_unique_id_mismatch()

        current_delay = entry.data.get(CONF_SCREENSHOT_DELAY, 0)

        if user_input is not None:
            try:
                delay = _coerce_non_negative_int(user_input[CONF_SCREENSHOT_DELAY])
            except Exception:
                try:
                    int(user_input.get(CONF_SCREENSHOT_DELAY))
                    errors[CONF_SCREENSHOT_DELAY] = "must_be_non_negative"
                except Exception:
                    errors["base"] = "invalid_input"
            else:
                new_data = dict(entry.data)
                new_data[CONF_SCREENSHOT_DELAY] = delay
                # Update the same entry and reload platforms
                return self.async_update_reload_and_abort(
                    entry,
                    data_updates=new_data,
                )

        data_schema = vol.Schema(
            {vol.Required(CONF_SCREENSHOT_DELAY, default=current_delay): int}
        )
        return self.async_show_form(
            step_id="reconfigure", data_schema=data_schema, errors=errors
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        """Return a minimal OptionsFlow that points users to Reconfigure."""
        return ReolinkThumbsOptionsFlow(config_entry)


class ReolinkThumbsOptionsFlow(config_entries.OptionsFlowWithConfigEntry):
    """Abort immediately with a friendly message, avoiding 500 errors."""

    async def async_step_init(self, user_input=None):
        # Show a clean abort notice; user should use the overflow menu → Reconfigure.
        raise data_entry_flow.AbortFlow(reason="use_reconfigure")
