from __future__ import annotations

from aiogram import Bot
from aiogram.types import Message

from bot.db import ChannelSettings
from bot.keyboards import build_subscribe_keyboard


async def apply_signature(bot: Bot, message: Message, settings: ChannelSettings) -> bool:
    if settings.signature_mode == "button":
        await bot.edit_message_reply_markup(
            chat_id=message.chat.id,
            message_id=message.message_id,
            reply_markup=build_subscribe_keyboard(settings.button_text, settings.subscribe_url),
        )
        return True

    signature_text = settings.text_template.format(url=settings.subscribe_url)

    if message.text:
        if signature_text in message.text:
            return False
        await bot.edit_message_text(
            chat_id=message.chat.id,
            message_id=message.message_id,
            text=f"{message.text}\n\n{signature_text}",
            entities=message.entities,
            reply_markup=message.reply_markup,
        )
        return True

    if message.caption:
        if signature_text in message.caption:
            return False
        await bot.edit_message_caption(
            chat_id=message.chat.id,
            message_id=message.message_id,
            caption=f"{message.caption}\n\n{signature_text}",
            caption_entities=message.caption_entities,
            reply_markup=message.reply_markup,
        )
        return True

    return False
