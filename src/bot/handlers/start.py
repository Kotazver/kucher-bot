from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.loggers import logging

router = Router(name=__name__)


@router.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer("Hello, user")
