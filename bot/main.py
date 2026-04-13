from __future__ import annotations

import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from bot.config import load_config
from bot.db import Database
from bot.handlers import build_channel_posts_router, build_common_router, build_private_router


def setup_logging(log_level: str) -> None:
    logging.basicConfig(
        level=getattr(logging, log_level, logging.INFO),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def create_dispatcher() -> Dispatcher:
    dispatcher = Dispatcher()
    dispatcher.include_router(build_common_router())
    dispatcher.include_router(build_private_router())
    dispatcher.include_router(build_channel_posts_router())
    return dispatcher


async def main() -> None:
    config = load_config()
    setup_logging(config.log_level)
    database = Database(config.database_path)
    database.initialize()

    bot = Bot(
        token=config.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dispatcher = create_dispatcher()

    await dispatcher.start_polling(bot, config=config, db=database)


if __name__ == "__main__":
    asyncio.run(main())
