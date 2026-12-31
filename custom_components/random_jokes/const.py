"""Constants for the Random Jokes integration."""

DOMAIN = "random_jokes"

CONF_LABEL = "label"
CONF_LANGUAGE = "language"
CONF_PERIOD = "period"

# Update period in seconds
PERIOD_HOURLY = 3600
PERIOD_DAILY = 86400
PERIOD_WEEKLY = 604800

PERIODS = {
    "hourly": PERIOD_HOURLY,
    "daily": PERIOD_DAILY,
    "weekly": PERIOD_WEEKLY,
}

LANGUAGES = ["en", "es", "fr", "de", "nl", "it"]

SERVICE_GET_RANDOM_JOKE = "get_random_joke"
