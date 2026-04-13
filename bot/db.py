from __future__ import annotations

import sqlite3
from contextlib import closing
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from bot.config import Config


@dataclass(slots=True)
class ChannelSettings:
    channel_id: int
    channel_title: str
    signature_mode: str
    button_text: str
    subscribe_url: str
    text_template: str
    updated_at: str


class Database:
    def __init__(self, database_path: str) -> None:
        self.database_path = database_path

    def initialize(self) -> None:
        Path(self.database_path).parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(self.database_path)) as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS channel_settings (
                    channel_id INTEGER PRIMARY KEY,
                    channel_title TEXT NOT NULL DEFAULT '',
                    signature_mode TEXT NOT NULL,
                    button_text TEXT NOT NULL,
                    subscribe_url TEXT NOT NULL,
                    text_template TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            connection.commit()

    def get_or_create_channel_settings(
        self,
        channel_id: int,
        channel_title: str,
        config: Config,
    ) -> ChannelSettings:
        settings = self.get_channel_settings(channel_id)
        if settings is not None:
            if channel_title and channel_title != settings.channel_title:
                return self.update_channel_settings(channel_id, channel_title=channel_title)
            return settings

        timestamp = _utc_now()
        with closing(sqlite3.connect(self.database_path)) as connection:
            connection.execute(
                """
                INSERT INTO channel_settings (
                    channel_id, channel_title, signature_mode, button_text,
                    subscribe_url, text_template, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    channel_id,
                    channel_title,
                    "button",
                    config.button_text,
                    config.subscribe_url,
                    config.text_template,
                    timestamp,
                ),
            )
            connection.commit()

        return ChannelSettings(
            channel_id=channel_id,
            channel_title=channel_title,
            signature_mode="button",
            button_text=config.button_text,
            subscribe_url=config.subscribe_url,
            text_template=config.text_template,
            updated_at=timestamp,
        )

    def get_channel_settings(self, channel_id: int) -> ChannelSettings | None:
        with closing(sqlite3.connect(self.database_path)) as connection:
            row = connection.execute(
                """
                SELECT channel_id, channel_title, signature_mode, button_text,
                       subscribe_url, text_template, updated_at
                FROM channel_settings
                WHERE channel_id = ?
                """,
                (channel_id,),
            ).fetchone()

        if row is None:
            return None
        return ChannelSettings(*row)

    def list_channels(self) -> list[ChannelSettings]:
        with closing(sqlite3.connect(self.database_path)) as connection:
            rows = connection.execute(
                """
                SELECT channel_id, channel_title, signature_mode, button_text,
                       subscribe_url, text_template, updated_at
                FROM channel_settings
                ORDER BY channel_title, channel_id
                """
            ).fetchall()

        return [ChannelSettings(*row) for row in rows]

    def update_channel_settings(self, channel_id: int, **fields: str) -> ChannelSettings:
        allowed_fields = {
            "channel_title",
            "signature_mode",
            "button_text",
            "subscribe_url",
            "text_template",
        }
        updates = {key: value for key, value in fields.items() if key in allowed_fields and value is not None}
        if not updates:
            settings = self.get_channel_settings(channel_id)
            if settings is None:
                raise ValueError(f"Unknown channel_id: {channel_id}")
            return settings

        updates["updated_at"] = _utc_now()
        assignments = ", ".join(f"{key} = ?" for key in updates)
        values = list(updates.values()) + [channel_id]

        with closing(sqlite3.connect(self.database_path)) as connection:
            cursor = connection.execute(
                f"UPDATE channel_settings SET {assignments} WHERE channel_id = ?",
                values,
            )
            connection.commit()
            rowcount = cursor.rowcount

        if rowcount == 0:
            raise ValueError(f"Unknown channel_id: {channel_id}")

        settings = self.get_channel_settings(channel_id)
        if settings is None:
            raise ValueError(f"Unknown channel_id: {channel_id}")
        return settings


def _utc_now() -> str:
    return datetime.now(UTC).isoformat()
