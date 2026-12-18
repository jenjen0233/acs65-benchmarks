import os

ENV_VAR = "CENSUS_API_KEY"


class ConfigError(RuntimeError):
    """Raised when required configuration is missing or invalid"""


def get_api_key() -> str:
    """Return the Census API key or raise ConfigError if missing."""

    # set "" for the non-existing key, which return None and python will execute,
    # so strip() of None will lead to AttributeError
    api_key = os.environ.get(ENV_VAR, "").strip()
    if not api_key:  # if the api key is not there, empty
        raise ConfigError(f"{ENV_VAR} is missing. Set it in .env. See .env.example.")
    return api_key
