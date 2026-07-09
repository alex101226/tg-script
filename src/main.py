from __future__ import annotations

import argparse
import asyncio
import logging
import os

from dotenv import load_dotenv
from telethon import TelegramClient

from src.config import load_config
from src.filter import KeywordFilter
from src.listener import MessageListener
from src.notifier import TelegramNotifier
from src.storage import MessageStore


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Filter Telegram messages for remote frontend jobs.")
    parser.add_argument(
        "--config",
        default="config.yaml",
        help="Path to config YAML file. Defaults to config.yaml.",
    )
    return parser.parse_args()


async def run() -> None:
    args = parse_args()
    load_dotenv()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )

    api_id = _required_env_int("TG_API_ID")
    api_hash = _required_env("TG_API_HASH")
    session_name = os.getenv("TG_SESSION_NAME", "tg_job_filter")
    config = load_config(args.config)

    client = TelegramClient(session_name, api_id, api_hash)
    await client.start()
    logger = logging.getLogger(__name__)
    logger.info("Telegram client started.")

    store = MessageStore(config.storage.sqlite_path)
    try:
        listener = MessageListener(
            client=client,
            keyword_filter=KeywordFilter(
                include_keywords=config.filter.include_keywords,
                exclude_keywords=config.filter.exclude_keywords,
            ),
            store=store,
            notifier=TelegramNotifier(client, config.notify.target),
            chats=config.listen.chats,
        )
        await listener.start()
    finally:
        store.close()
        await client.disconnect()


def _required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def _required_env_int(name: str) -> int:
    value = _required_env(name)
    try:
        return int(value)
    except ValueError as exc:
        raise RuntimeError(f"Environment variable {name} must be an integer.") from exc


if __name__ == "__main__":
    asyncio.run(run())
