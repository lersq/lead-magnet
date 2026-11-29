from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware, Bot
from aiogram.enums import ChatMemberStatus
from aiogram.exceptions import TelegramBadRequest
from aiogram.types import CallbackQuery, Message, TelegramObject

from lead_magnet.config import config
from lead_magnet.keyboards import get_subscribe_keyboard

ALLOWED_STATUSES = {
    ChatMemberStatus.MEMBER,
    ChatMemberStatus.ADMINISTRATOR,
    ChatMemberStatus.CREATOR,
}


class SubscriptionMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        if not isinstance(event, (Message, CallbackQuery)):
            return await handler(event, data)

        user = event.from_user
        bot: Bot = data["bot"]

        if not user:
            return None

        try:
            member = await bot.get_chat_member(
                chat_id=config.channel_id,
                user_id=user.id,
            )
            is_subscribed = member.status in ALLOWED_STATUSES
        except TelegramBadRequest:
            is_subscribed = False

        if not is_subscribed:
            text = "Подпишитесь на канал и нажмите кнопку проверки ниже. 👇"
            if isinstance(event, Message):
                await event.answer(text, reply_markup=get_subscribe_keyboard())
            elif isinstance(event, CallbackQuery):
                await event.answer(
                    "Вы еще не подписались на канал.",
                    show_alert=True,
                )
            return None

        return await handler(event, data)
