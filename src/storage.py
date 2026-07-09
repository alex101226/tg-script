from __future__ import annotations

import sqlite3
from pathlib import Path


class MessageStore:
    def __init__(self, sqlite_path: str | Path) -> None:
        self.sqlite_path = Path(sqlite_path)
        self.sqlite_path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(self.sqlite_path)
        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS processed_messages (
                chat_id INTEGER NOT NULL,
                message_id INTEGER NOT NULL,
                processed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (chat_id, message_id)
            )
            """
        )
        self.connection.commit()

    def has_processed(self, chat_id: int, message_id: int) -> bool:
        cursor = self.connection.execute(
            "SELECT 1 FROM processed_messages WHERE chat_id = ? AND message_id = ?",
            (chat_id, message_id),
        )
        return cursor.fetchone() is not None

    def mark_processed(self, chat_id: int, message_id: int) -> bool:
        cursor = self.connection.execute(
            """
            INSERT OR IGNORE INTO processed_messages (chat_id, message_id)
            VALUES (?, ?)
            """,
            (chat_id, message_id),
        )
        self.connection.commit()
        return cursor.rowcount == 1

    def close(self) -> None:
        self.connection.close()

    def __enter__(self) -> "MessageStore":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()
