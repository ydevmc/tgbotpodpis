from __future__ import annotations

from aiogram import Router
from aiogram.filters import Command, CommandObject
from aiogram.types import Message

from bot.db import Database


ALLOWED_MODES = {"button", "text"}


def parse_channel_command_args(raw_args: str | None) -> tuple[int, str]:
    if not raw_args:
        raise ValueError("channel_id and value are required")

    parts = raw_args.strip().split(maxsplit=1)
    if len(parts) != 2:
        raise ValueError("channel_id and value are required")

    try:
        channel_id = int(parts[0])
    except ValueError as exc:
        raise ValueError("channel_id must be integer") from exc

    value = parts[1].strip()
    if not value:
        raise ValueError("value is required")

    return channel_id, value


def format_settings_message(settings) -> str:
    return (
        f"Канал: {settings.channel_title or '-'}\n"
        f"ID: {settings.channel_id}\n"
        f"Режим: {settings.signature_mode}\n"
        f"Текст кнопки: {settings.button_text}\n"
        f"Ссылка: {settings.subscribe_url}\n"
        f"Текстовая подпись: {settings.text_template}"
    )


def build_router() -> Router:
    private_router = Router(name="private")

    @private_router.message(Command("channels"))
    async def list_channels(message: Message, db: Database) -> None:
        if message.chat.type != "private":
            return

        channels = db.list_channels()
        if not channels:
            await message.answer("Пока нет известных каналов. Бот добавит их после первого channel_post.")
            return

        lines = [f"{channel.channel_title or '-'} | {channel.channel_id} | {channel.signature_mode}" for channel in channels]
        await message.answer("Известные каналы:\n" + "\n".join(lines))

    @private_router.message(Command("show_settings"))
    async def show_settings(message: Message, command: CommandObject, db: Database) -> None:
        if message.chat.type != "private":
            return

        channel_id, _ = parse_channel_command_args(f"{command.args} _")
        settings = db.get_channel_settings(channel_id)
        if settings is None:
            await message.answer("Канал не найден в базе. Он появится после первого поста.")
            return

        await message.answer(format_settings_message(settings))

    @private_router.message(Command("set_mode"))
    async def set_mode(message: Message, command: CommandObject, db: Database) -> None:
        if message.chat.type != "private":
            return

        try:
            channel_id, mode = parse_channel_command_args(command.args)
        except ValueError as exc:
            await message.answer(str(exc))
            return

        if mode not in ALLOWED_MODES:
            await message.answer("Режим должен быть button или text")
            return

        try:
            settings = db.update_channel_settings(channel_id, signature_mode=mode)
        except ValueError:
            await message.answer("Канал не найден в базе. Он появится после первого поста.")
            return

        await message.answer("Режим обновлён.\n\n" + format_settings_message(settings))

    @private_router.message(Command("set_button_text"))
    async def set_button_text(message: Message, command: CommandObject, db: Database) -> None:
        if message.chat.type != "private":
            return

        try:
            channel_id, value = parse_channel_command_args(command.args)
            settings = db.update_channel_settings(channel_id, button_text=value)
        except ValueError as exc:
            await message.answer(str(exc))
            return

        await message.answer("Текст кнопки обновлён.\n\n" + format_settings_message(settings))

    @private_router.message(Command("set_url"))
    async def set_url(message: Message, command: CommandObject, db: Database) -> None:
        if message.chat.type != "private":
            return

        try:
            channel_id, value = parse_channel_command_args(command.args)
            settings = db.update_channel_settings(channel_id, subscribe_url=value)
        except ValueError as exc:
            await message.answer(str(exc))
            return

        await message.answer("Ссылка обновлена.\n\n" + format_settings_message(settings))

    @private_router.message(Command("set_text_template"))
    async def set_text_template(message: Message, command: CommandObject, db: Database) -> None:
        if message.chat.type != "private":
            return

        try:
            channel_id, value = parse_channel_command_args(command.args)
        except ValueError as exc:
            await message.answer(str(exc))
            return

        if "{url}" not in value:
            await message.answer("Шаблон должен содержать {url}")
            return

        try:
            settings = db.update_channel_settings(channel_id, text_template=value)
        except ValueError:
            await message.answer("Канал не найден в базе. Он появится после первого поста.")
            return

        await message.answer("Текстовая подпись обновлена.\n\n" + format_settings_message(settings))

    return private_router


router = build_router()
