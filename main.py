import asyncio
import logging
import os

from aiogram import Bot, Dispatcher

# thirdparty libs
from dotenv import load_dotenv

# router imports
from src.bot.handlers.start import router as start_router
from src.bot.handlers.video import router as video_router
from src.bot.middleware.user import UserMiddleware
from src.config.constants import DATABASE_PATH
from src.database.connection import init_db
from src.services.clean_chat import Cleaner

load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is not set")

# creating bot instance
bot = Bot(token=BOT_TOKEN)

# creating cleaner instance
cleaner = Cleaner(bot)

# creating dispatcher and including routers
dispatcher = Dispatcher(cleaner=cleaner)
dispatcher.message.outer_middleware(UserMiddleware())
dispatcher.callback_query.outer_middleware(UserMiddleware())

dispatcher.include_router(start_router)
dispatcher.include_router(video_router)


async def main() -> None:
    await init_db(DATABASE_PATH)


    try:
        await dispatcher.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
