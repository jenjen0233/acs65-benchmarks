import pytest

from acs65_benchmarks.config import ENV_VAR, ConfigError, get_api_key


def test_returns_key_when_set(monkeypatch):
    monkeypatch.setenv(ENV_VAR, "test-key")
    assert get_api_key() == "test-key"


def test_raises_when_missing(monkeypatch):
    monkeypatch.delenv(ENV_VAR, raising=False)
    with pytest.raises(ConfigError):
        get_api_key()


@pytest.mark.parametrize("value", ["", " "])
def test_raises_when_empty_or_whitespace(monkeypatch, value):
    monkeypatch.setenv(ENV_VAR, value)
    with pytest.raises(ConfigError):
        get_api_key()
