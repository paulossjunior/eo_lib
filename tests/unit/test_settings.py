import pytest

from eo_lib.settings import Settings, SettingsError


@pytest.mark.parametrize(
    "raw,expected",
    [
        ("true", True),
        ("TRUE", True),
        ("1", True),
        ("yes", True),
        ("on", True),
        ("false", False),
        ("0", False),
        ("no", False),
        ("off", False),
    ],
)
def test_settings_from_env_parses_bool(monkeypatch, raw, expected):
    monkeypatch.setenv("EO_LIB_STRICT", raw)
    settings = Settings.from_env()
    assert settings.strict is expected


def test_settings_from_env_validates_log_level(monkeypatch):
    monkeypatch.setenv("EO_LIB_LOG_LEVEL", "NOPE")
    with pytest.raises(SettingsError):
        Settings.from_env()


def test_settings_from_env_parses_data_dir(monkeypatch, tmp_path):
    monkeypatch.setenv("EO_LIB_DATA_DIR", str(tmp_path))
    settings = Settings.from_env()
    assert settings.data_dir == tmp_path
