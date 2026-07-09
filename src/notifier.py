from __future__ import annotations

from dataclasses import dataclass
from html import escape

from telethon import TelegramClient


@dataclass(frozen=True)
class Notification:
    source_title: str
    matched_keywords: list[str]
    text: str
    message_link: str | None = None


class TelegramNotifier:
    def __init__(self, client: TelegramClient, target: str | int) -> None:
        self.client = client
        self.target = target

    async def send(self, notification: Notification) -> None:
        await self.client.send_message(
            self.target,
            format_notification(notification),
            parse_mode="html",
            link_preview=False,
        )


def format_notification(notification: Notification) -> str:
    keywords = ", ".join(notification.matched_keywords) or "unknown"
    link_line = (
        f"\n链接：{escape(notification.message_link)}"
        if notification.message_link
        else ""
    )
    return (
        "<b>【远程前端消息命中】</b>\n\n"
        f"来源：{escape(notification.source_title)}\n"
        f"命中：{escape(keywords)}"
        f"{link_line}\n\n"
        f"原文：\n{escape(notification.text)}"
    )
