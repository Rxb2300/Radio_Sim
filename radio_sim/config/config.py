from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List


class ConfigError(Exception):
    pass


class Config:

    def __init__(self, cfg: Dict[str, Any]) -> None:
        self._cfg = cfg

    def get(self, path: str, default: Any = None, required: bool = False) -> Any:
        keys = path.split(".")
        val = self._cfg
        for key in keys:
            if isinstance(val, dict):
                val = val.get(key)
                if val is None:
                    if required:
                        raise ConfigError(f"Required config key '{path}' not found.")
                    return default
            else:
                if required:
                    raise ConfigError(f"Required config key '{path}' not found.")
                return default
        return val

    def get_str(self, path: str, default: str = "", required: bool = False) -> str:
        val = self.get(path, default=default, required=required)
        return str(val)

    def get_int(self, path: str, default: int = 0, required: bool = False) -> int:
        val = self.get(path, default=default, required=required)
        return int(val)

    def get_bool(
        self, path: str, default: bool = False, required: bool = False
    ) -> bool:
        val = self.get(path, default=default, required=required)
        return bool(val)

    def get_path(
        self, path: str, default: Path = Path(), required: bool = False
    ) -> Path:
        val = self.get(path, default=default, required=required)
        return Path(val) if val else default

    def get_dict(self, path: str, default: dict = None) -> dict:
        val = self.get(path, default=default if default is not None else {})
        return dict(val) if val else {}

    def get_list(self, path: str, default: List[Any] = None) -> List[Any]:
        val = self.get(path, default=default if default is not None else [])
        return list(val) if val else []

    def get_path_list(self, path: str, default: List[Path] = None) -> List[Path]:
        raw_list = self.get_list(path, default=default or [])
        return [Path(item) for item in raw_list]

    @property
    def raw(self) -> dict:
        return self._cfg

    def __str__(self) -> str:
        class_name = self.__class__.__name__
        properties = self._get_all_properties()

        if not properties:
            return f"<{class_name} (no properties)>"

        props_str = "\n".join(
            f"  {name}: {value}" for name, value in properties.items()
        )
        return f"<{class_name}:\n{props_str}\n>"

    def __repr__(self) -> str:
        properties = self._get_all_properties()
        return f"{self.__class__.__name__}(len={len(properties)})"

    def _get_all_properties(self) -> Dict[str, Any]:
        result = {}

        for cls in type(self).__mro__:
            for name, value in cls.__dict__.items():
                if isinstance(value, property) and name not in result:
                    try:
                        result[name] = getattr(self, name)
                    except Exception as e:
                        result[name] = f"<Error retrieving property: {e}>"
        return result


__all__ = ["Config", "ConfigError"]
