from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

import yaml
from dotenv import find_dotenv, load_dotenv

from .config import Config


def load_env_impl() -> None:
    try:
        env_file = find_dotenv(usecwd=True)
        if env_file:
            load_dotenv(env_file, override=False)
            return
    except Exception:
        pass

    here = Path(__file__).resolve().parent
    for _ in range(5):
        env_path = here / ".env"
        if env_path.is_file():
            _load_env_file(env_path)
            return
        if here.parent == here:
            break
        here = here.parent


def _load_env_file(env_path: Path) -> None:
    try:
        text = env_path.read_text(encoding="utf-8")
    except Exception:
        return

    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip()
        if value and (
            (value[0] == value[-1]) or (value[0] == '"' and value[-1] == '"')
        ):
            value = value[1:-1]
        if key and value and key not in os.environ:
            os.environ[key] = value


def load_config_impl(path: Optional[str] = None) -> Config:
    if path is None:
        path = str(Path(__file__).parent / "config.yaml")

    with open(path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f) or {}
    return Config(cfg)


__all__ = ["load_env_impl", "load_config_impl"]
