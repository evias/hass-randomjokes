# Random Jokes for Home Assistant

<div align="center">

[![Random Jokes](./custom_components/random_jokes/brand/hass-randomjokes-cover.png)](https://buymeacoffee.com/evias)

[![hacs_badge](https://img.shields.io/badge/HACS-Custom-blue.svg)](https://github.com/hacs/integration)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Version](https://img.shields.io/github/v/tag/evias/hass-randomjokes)](https://github.com/evias/hass-randomjokes)

</div>

A [Home Assistant](https://www.home-assistant.io) custom integration that delivers a **random joke** on a schedule you choose, in the language you choose. 🎭

Each configured entry creates a `sensor.random_joke_xxx` entity. The sensor **state** holds the last update timestamp, while the joke itself is stored in the `text` attribute (states are limited to 256 characters).

## Features

- ✅ Config flow setup — no YAML required
- ✅ Six bundled languages: English 🇬🇧, Spanish 🇪🇸, French 🇫🇷, German 🇩🇪, Dutch 🇳🇱 and Italian 🇮🇹
- ✅ Configurable update period: hourly, daily or weekly
- ✅ On-demand joke refresh via a companion **button** entity
- ✅ `random_jokes.get_random_joke` **action** accepting one or more `entity_id`

## Installation

### Add to my HomeAssistant

[![Open your Home Assistant instance and open a repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=evias&repository=hass-randomjokes)

### Marketplace (HACS) — recommended

1. Make sure [HACS](https://hacs.xyz) is installed.
2. Add this repository to HACS as a **custom repository** (category: *Integration*):
   `https://github.com/evias/hass-randomjokes`
3. Click **Download** on *Random Jokes*.
4. Restart Home Assistant.

### Manual

1. Copy the `custom_components/random_jokes` folder into the `custom_components` directory of your Home Assistant configuration.
2. Restart Home Assistant.

## Configuration

1. Go to **Settings → Devices & Services → Add Integration**.
2. Search for **Random Jokes**.
3. Fill in:
   - **Label** — a friendly name (used to slugify the entity id, e.g. `Kitchen Jokes` → `sensor.random_joke_kitchen_jokes`)
   - **Language** — one of `en`, `es`, `fr`, `de`, `nl`, `it`
   - **Update period** — `hourly`, `daily` or `weekly`

You can change the language and period later via the integration **Configure** (options) dialog.

## Entities

For each config entry you get:

| Entity | Purpose |
|---|---|
| `sensor.random_joke_xxx` | Holds the joke in the `text` attribute; state is the last update timestamp |
| `button.random_joke_xxx_new_joke` | Press to fetch a new random joke on demand |

### Sensor attributes

| Attribute | Description |
|---|---|
| `text` | The currently selected joke |
| `language` | Configured language code |
| `period` | Configured update period |
| `last_update` | ISO timestamp of the last joke update |

## Actions

### `random_jokes.get_random_joke`

Pick a new joke on demand for one or more sensors:

```yaml
action: random_jokes.get_random_joke
data:
  entity_id: sensor.random_joke_kitchen_jokes
```

Or target the entity directly:

```yaml
action: random_jokes.get_random_joke
target:
  entity_id: sensor.random_joke_kitchen_jokes
```

## Example automation

Announce a fresh joke every morning:

```yaml
automation:
  - alias: "Morning joke"
    trigger:
      - platform: time
        at: "08:00:00"
    action:
      - action: random_jokes.get_random_joke
        target:
          entity_id: sensor.random_joke_kitchen_jokes
      - action: notify.persistent_notification
        data:
          title: "😄 Joke of the day"
          message: "{{ state_attr('sensor.random_joke_kitchen_jokes', 'text') }}"
```

## Support

If this integration makes you smile, consider supporting its development:

<a href="https://buymeacoffee.com/evias" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me A Coffee" width="180"></a>

## License

[MIT](LICENSE)
