from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class ListenConfig:
    chats: list[str | int]


@dataclass(frozen=True)
class NotifyConfig:
    target: str | int
    mode: str


@dataclass(frozen=True)
class FilterConfig:
    include_keywords: list[str]
    exclude_keywords: list[str]


@dataclass(frozen=True)
class StorageConfig:
    sqlite_path: Path


@dataclass(frozen=True)
class AppConfig:
    listen: ListenConfig
    notify: NotifyConfig
    filter: FilterConfig
    storage: StorageConfig


DEFAULT_INCLUDE_KEYWORDS = ["远程", "前端", "ai前端"]
DEFAULT_EXCLUDE_KEYWORDS = ["成人视频"]


def load_config(path: str | Path = "config.yaml") -> AppConfig:
    config_path = Path(path)
    if not config_path.exists():
        raise FileNotFoundError(
            f"Config file not found: {config_path}. Copy config.example.yaml to config.yaml first."
        )

    with config_path.open("r", encoding="utf-8") as file:
        raw = yaml.safe_load(file) or {}

    listen = _as_mapping(raw.get("listen"))
    notify = _as_mapping(raw.get("notify"))
    filter_config = _as_mapping(raw.get("filter"))
    storage = _as_mapping(raw.get("storage"))

    return AppConfig(
        listen=ListenConfig(chats=_as_list(listen.get("chats"))),
        notify=NotifyConfig(
            target=notify.get("target", "me"),
            mode=_as_notify_mode(notify.get("mode", "realtime")),
        ),
        filter=FilterConfig(
            include_keywords=_as_str_list(
                filter_config.get("include_keywords"), DEFAULT_INCLUDE_KEYWORDS
            ),
            exclude_keywords=_as_str_list(
                filter_config.get("exclude_keywords"), DEFAULT_EXCLUDE_KEYWORDS
            ),
        ),
        storage=StorageConfig(
            sqlite_path=Path(storage.get("sqlite_path", "data/messages.sqlite3"))
        ),
    )


def _as_mapping(value: Any) -> dict[str, Any]:
    return value if isinstance(value, dict) else {}


def _as_list(value: Any) -> list[str | int]:
    if value is None:
        return []
    if not isinstance(value, list):
        raise ValueError("Expected a list in config.")
    return value


def _as_str_list(value: Any, default: list[str]) -> list[str]:
    if value is None:
        return default
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ValueError("Expected a list of strings in config.")
    return value


def _as_notify_mode(value: Any) -> str:
    if value != "realtime":
        raise ValueError("notify.mode currently supports only 'realtime'.")
    return value
