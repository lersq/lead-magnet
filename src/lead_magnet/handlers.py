from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import CallbackQuery, FSInputFile, Message

from lead_magnet.config import config
from lead_magnet.middlewares import SubscriptionMiddleware

router = Router()
router.message.middleware(SubscriptionMiddleware())
router.callback_query.middleware(SubscriptionMiddleware())


async def send_award(message: Message) -> None:
    award_file = FSInputFile(path=config.award_path, filename=config.award_name)

    await message.answer_document(
        caption="Спасибо за подписку!\n\nВот ваш бонусный материал.",
        document=award_file,
    )


@router.message(Command("start"))
async def cmd_start(message: Message) -> None:
    await send_award(message)


@router.callback_query(F.data == "check_subscription")
async def cb_check_subscription(callback: CallbackQuery) -> None:
    if isinstance(callback.message, Message):
        await callback.message.delete()
        await send_award(callback.message)
    await callback.answer()
