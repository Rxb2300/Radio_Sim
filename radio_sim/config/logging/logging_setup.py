import logging
import logging.handlers
import sys
from pathlib import Path

import colorama
from colorama import Fore, Style

from .loggingconfig import LoggingConfig


def setup_logging(cfg: LoggingConfig) -> None:
    """
    Configure root logging using the provided LoggingConfig.
    - colored console handler (to stdout) if console_output is True (uses colorama)
    - rotating file handler if write_to_file is True (max_file_size interpreted as MB)
    """
    if cfg is None:
        return

    # initialize colorama (safe on Windows)
    colorama.init()

    # Level and format
    level_name = (cfg.level or "").upper()
    log_level = getattr(logging, level_name, logging.INFO)
    format_str = cfg.format or "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

    # Base formatter (used for file)
    base_formatter = logging.Formatter(format_str)

    # Colored formatter for console only
    class ColoredFormatter(logging.Formatter):
        LEVEL_COLORS = {
            logging.DEBUG: Fore.CYAN,
            logging.INFO: Fore.GREEN,
            logging.WARNING: Fore.YELLOW,
            logging.ERROR: Fore.RED,
            logging.CRITICAL: Fore.RED + Style.BRIGHT,
        }

        def format(self, record: logging.LogRecord) -> str:
            formatted = super().format(record)
            color = self.LEVEL_COLORS.get(record.levelno, Fore.WHITE)
            return f"{color}{formatted}{Style.RESET_ALL}"

    handlers = []

    # Console handler (colored)
    if cfg.console_output:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(ColoredFormatter(format_str))
        handlers.append(console_handler)

    # File handler (Rotating) - non-colored
    if cfg.write_to_file:
        file_path = Path(cfg.file_path or "logs/radio_sim.log")
        # Ensure parent directory exists
        if file_path.parent and not file_path.parent.exists():
            file_path.parent.mkdir(parents=True, exist_ok=True)

        # Interpret max_file_size as MB (fallback to 10 MB if invalid)
        try:
            max_mb = int(cfg.max_file_size)
            if max_mb <= 0:
                max_mb = 10
        except Exception:
            max_mb = 10
        max_bytes = max_mb * 1024 * 1024

        try:
            backup_count = max(0, int(cfg.backup_count))
        except Exception:
            backup_count = 5

        file_handler = logging.handlers.RotatingFileHandler(
            filename=str(file_path),
            maxBytes=max_bytes,
            backupCount=backup_count,
            encoding="utf-8",
        )
        file_handler.setFormatter(base_formatter)
        handlers.append(file_handler)

    # Configure root logger: remove existing handlers to avoid duplicates, then add ours
    root = logging.getLogger()
    root.setLevel(log_level)
    for h in list(root.handlers):
        root.removeHandler(h)
    for h in handlers:
        root.addHandler(h)

    root.info("Logging is set up with level: %s", cfg.level)


__all__ = ["setup_logging"]
