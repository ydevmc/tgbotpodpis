from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message


START_TEXT = (
    "Бот запущен. Добавьте меня администратором канала с правом редактирования сообщений.\n\n"
    "Команды в личке:\n"
    "/channels\n"
    "/show_settings CHANNEL_ID\n"
    "/set_mode CHANNEL_ID button|text\n"
    "/set_button_text CHANNEL_ID ТЕКСТ\n"
    "/set_url CHANNEL_ID URL\n"
    "/set_text_template CHANNEL_ID ШАБЛОН_С_{url}"
)


def build_router() -> Router:
    common_router = Router(name="common")

    @common_router.message(CommandStart())
    async def command_start_handler(message: Message) -> None:
        await message.answer(START_TEXT)

    return common_router


router = build_router()
