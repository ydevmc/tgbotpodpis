from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def build_subscribe_keyboard(button_text: str, subscribe_url: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text=button_text, url=subscribe_url)]]
    )
