from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.loggers import logging

from src.services.cache import registered_users
from src.database.register_user import register_user
from src.services.i18n import translate

router = Router(name=__name__)

logger = logging.getLogger(__name__)


@router.message(CommandStart())
async def start_handler(message: Message) -> None:
    if message.from_user.id not in registered_users:
        await register_user(
            message.from_user.id,
            message.from_user.first_name,
            message.from_user.language_code or "en",
        )

        registered_users.add(message.from_user.id)

        logger.info(
            "New user: %s with user_id %i!",
            message.from_user.first_name,
            message.from_user.id,
        )

    await message.answer(translate("greeting"), message.from_user.language_code)
