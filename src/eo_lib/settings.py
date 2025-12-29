from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping, Optional


class SettingsError(ValueError):
    pass


def _parse_bool(value: str) -> bool:
    normalized = value.strip().lower()
    if normalized in {"1", "true", "t", "yes", "y", "on"}:
        return True
    if normalized in {"0", "false", "f", "no", "n", "off"}:
        return False
    raise SettingsError(
        f"Invalid boolean value {value!r}. Expected one of: true/false, 1/0, yes/no, on/off."
    )


def _get(environ: Mapping[str, str], key: str) -> Optional[str]:
    value = environ.get(key)
    if value is None:
        return None
    value = value.strip()
    return value if value else None


@dataclass(frozen=True, slots=True)
class Settings:
    """Runtime configuration for EO Lib.

    Consuming applications SHOULD configure EO Lib via environment variables using the
    `EO_LIB_` prefix.

    Examples:
      - EO_LIB_LOG_LEVEL=DEBUG
      - EO_LIB_STRICT=true
      - EO_LIB_DATA_DIR=/data/eo
    """

    log_level: str = "INFO"
    strict: bool = False
    data_dir: Optional[Path] = None

    @staticmethod
    def from_env(
        environ: Mapping[str, str] = os.environ,
        *,
        prefix: str = "EO_LIB_",
    ) -> "Settings":
        log_level = _get(environ, f"{prefix}LOG_LEVEL") or "INFO"
        strict_raw = _get(environ, f"{prefix}STRICT")
        data_dir_raw = _get(environ, f"{prefix}DATA_DIR")

        strict = _parse_bool(strict_raw) if strict_raw is not None else False
        data_dir = Path(data_dir_raw).expanduser() if data_dir_raw is not None else None

        normalized_level = log_level.strip().upper()
        allowed = {"CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"}
        if normalized_level not in allowed:
            raise SettingsError(
                f"Invalid log level {log_level!r}. Expected one of: {', '.join(sorted(allowed))}."
            )

        return Settings(log_level=normalized_level, strict=strict, data_dir=data_dir)
