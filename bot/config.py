from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


DEFAULT_BUTTON_TEXT = "YDev / Подписаться"
DEFAULT_SUBSCRIBE_URL = "https://t.me/ydevstudio"
DEFAULT_TEXT_TEMPLATE = "YDev / Подписаться: {url}"
DEFAULT_DATABASE_PATH = "data/bot.sqlite3"
DEFAULT_LOG_LEVEL = "INFO"


@dataclass(slots=True)
class Config:
    bot_token: str
    button_text: str = DEFAULT_BUTTON_TEXT
    subscribe_url: str = DEFAULT_SUBSCRIBE_URL
    text_template: str = DEFAULT_TEXT_TEMPLATE
    database_path: str = DEFAULT_DATABASE_PATH
    log_level: str = DEFAULT_LOG_LEVEL


def load_config() -> Config:
    load_dotenv(override=False)

    bot_token = os.getenv("BOT_TOKEN", "").strip()
    if not bot_token:
        raise RuntimeError("BOT_TOKEN is required")

    return Config(
        bot_token=bot_token,
        button_text=os.getenv("BUTTON_TEXT", DEFAULT_BUTTON_TEXT).strip() or DEFAULT_BUTTON_TEXT,
        subscribe_url=os.getenv("SUBSCRIBE_URL", DEFAULT_SUBSCRIBE_URL).strip() or DEFAULT_SUBSCRIBE_URL,
        text_template=os.getenv("TEXT_TEMPLATE", DEFAULT_TEXT_TEMPLATE).strip() or DEFAULT_TEXT_TEMPLATE,
        database_path=os.getenv("DATABASE_PATH", DEFAULT_DATABASE_PATH).strip() or DEFAULT_DATABASE_PATH,
        log_level=os.getenv("LOG_LEVEL", DEFAULT_LOG_LEVEL).strip().upper() or DEFAULT_LOG_LEVEL,
    )
