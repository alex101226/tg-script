from __future__ import annotations

import logging
from typing import Sequence

from telethon import TelegramClient, events
from telethon.tl.custom import Message

from src.filter import KeywordFilter
from src.notifier import Notification, TelegramNotifier
from src.storage import MessageStore

logger = logging.getLogger(__name__)


class MessageListener:
    def __init__(
        self,
        client: TelegramClient,
        keyword_filter: KeywordFilter,
        store: MessageStore,
        notifier: TelegramNotifier,
        chats: Sequence[str | int],
    ) -> None:
        self.client = client
        self.keyword_filter = keyword_filter
        self.store = store
        self.notifier = notifier
        self.chats = list(chats)

    async def start(self) -> None:
        event_kwargs = {"chats": self.chats} if self.chats else {}

        @self.client.on(events.NewMessage(**event_kwargs))
        async def handler(event: events.NewMessage.Event) -> None:
            await self.handle_message(event.message)

        logger.info("Listening to %s", self.chats or "all available chats")
        await self.client.run_until_disconnected()

    async def handle_message(self, message: Message) -> bool:
        chat_id = _normalize_chat_id(message.chat_id)
        message_id = int(message.id)

        if self.store.has_processed(chat_id, message_id):
            logger.debug("Skip duplicate message chat_id=%s message_id=%s", chat_id, message_id)
            return False

        text = message.raw_text or ""
        result = self.keyword_filter.match(text)
        if not result.matched:
            self.store.mark_processed(chat_id, message_id)
            if result.excluded_keyword:
                logger.debug("Skip excluded message with keyword=%s", result.excluded_keyword)
            return False

        chat = await message.get_chat()
        notification = Notification(
            source_title=_get_chat_title(chat),
            matched_keywords=result.matched_keywords,
            text=text,
            message_link=_build_message_link(chat, message),
        )
        await self.notifier.send(notification)
        self.store.mark_processed(chat_id, message_id)
        logger.info("Forwarded matched message chat_id=%s message_id=%s", chat_id, message_id)
        return True


def _normalize_chat_id(chat_id: int | None) -> int:
    if chat_id is None:
        raise ValueError("Message chat_id is missing.")
    return int(chat_id)


def _get_chat_title(chat: object) -> str:
    title = getattr(chat, "title", None)
    if title:
        return str(title)
    username = getattr(chat, "username", None)
    if username:
        return f"@{username}"
    first_name = getattr(chat, "first_name", None)
    last_name = getattr(chat, "last_name", None)
    name = " ".join(part for part in [first_name, last_name] if part)
    return name or "Unknown chat"


def _build_message_link(chat: object, message: Message) -> str | None:
    username = getattr(chat, "username", None)
    if username:
        return f"https://t.me/{username}/{message.id}"

    chat_id = message.chat_id
    if chat_id is None:
        return None
    internal_id = str(chat_id)
    if internal_id.startswith("-100"):
        return f"https://t.me/c/{internal_id[4:]}/{message.id}"
    return None
