import asyncio
import logging
import os

# thirdparty libs
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher

# router imports
from src.bot.handlers.start import router as start_router
from src.bot.handlers.video import router as video_router
from src.bot.middleware.user import UserMiddleware
from src.database.connection import init_db

load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is not set")

# creating dispatcher and including routers
dispatcher = Dispatcher()
dispatcher.message.outer_middleware(UserMiddleware())
dispatcher.callback_query.outer_middleware(UserMiddleware())

dispatcher.include_router(start_router)
dispatcher.include_router(video_router)


async def main() -> None:
    await init_db()

    bot = Bot(token=BOT_TOKEN)

    try:
        await dispatcher.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
