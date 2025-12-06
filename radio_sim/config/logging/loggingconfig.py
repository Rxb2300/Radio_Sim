from __future__ import annotations

import logging
from pathlib import Path

from ..config import Config, ConfigError


class LoggingConfig(Config):

    @property
    def level(self) -> str:
        level_str = self.get_str("level", required=True).upper()
        level = getattr(logging, level_str, None)
        if level is None:
            raise ConfigError(f"Invalid logging level: {level_str}")
        return level_str

    @property
    def format(self) -> str:
        return self.get_str("format", required=True)

    @property
    def write_to_file(self) -> bool:
        return self.get_bool("write_to_file", required=True)

    @property
    def file_path(self) -> Path:
        return self.get_path("file_path", required=True)

    @property
    def max_file_size(self) -> int:
        return self.get_int("max_file_size", required=True)

    @property
    def backup_count(self) -> int:
        return self.get_int("backup_count", required=True)

    @property
    def console_output(self) -> bool:
        return self.get_bool("console_output", required=True)


__all__ = ["LoggingConfig"]
