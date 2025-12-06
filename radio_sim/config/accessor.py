from __future__ import annotations

from typing import Optional

from .config import Config
from .loader import load_config_impl, load_env_impl
from .logging import LoggingConfig

_config_instance: Optional[Config] = None
_env_loaded: bool = False


def load_env() -> None:
    global _env_loaded
    if not _env_loaded:
        load_env_impl()
        _env_loaded = True


def get_config(path: Optional[str] = None) -> Config:
    global _config_instance
    if _config_instance is None:
        load_env()
        _config_instance = load_config_impl(path)
    return _config_instance


def get_logging_config() -> LoggingConfig:
    cfg = get_config()
    return LoggingConfig(cfg.get_dict("logging"))


__all__ = ["load_env", "get_config", "get_logging_config"]
