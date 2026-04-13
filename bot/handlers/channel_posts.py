from __future__ import annotations

import logging

from aiogram import Bot, Router
from aiogram.types import Message

from bot.config import Config
from bot.db import Database
from bot.services.signatures import apply_signature

logger = logging.getLogger(__name__)


def build_router() -> Router:
    channel_router = Router(name="channel_posts")

    @channel_router.channel_post()
    async def handle_channel_post(message: Message, bot: Bot, config: Config, db: Database) -> None:
        try:
            settings = db.get_or_create_channel_settings(
                channel_id=message.chat.id,
                channel_title=message.chat.title or "",
                config=config,
            )
            updated = await apply_signature(bot, message, settings)
            if updated:
                logger.info(
                    "Applied signature chat_id=%s message_id=%s mode=%s",
                    message.chat.id,
                    message.message_id,
                    settings.signature_mode,
                )
            else:
                logger.info(
                    "Skipped signature chat_id=%s message_id=%s mode=%s",
                    message.chat.id,
                    message.message_id,
                    settings.signature_mode,
                )
        except Exception as exc:
            logger.warning(
                "Failed to process channel post chat_id=%s message_id=%s error=%s",
                message.chat.id,
                message.message_id,
                exc,
            )

    return channel_router


router = build_router()
