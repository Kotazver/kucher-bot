from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.loggers import logging

from src.services.i18n import translate
from src.services.user_service import ensure_user

router = Router(name=__name__)

logger = logging.getLogger(__name__)


@router.message(CommandStart())
async def start_handler(message: Message) -> None:
    user_data = await ensure_user(message)

    await message.answer(translate("greeting", user_data["language"]))
