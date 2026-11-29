from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from lead_magnet.config import config


def get_subscribe_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(
        text="Подписаться на канал",
        url=config.channel_url,
    )
    builder.button(
        text="Я подписался",
        callback_data="check_subscription",
    )
    builder.adjust(1)
    return builder.as_markup()
