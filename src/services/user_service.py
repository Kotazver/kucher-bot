from aiogram.types import User

from src.services.cache import user_cache
from src.database.user import load_user, register_user


async def ensure_user(telegram_user: User) -> dict:
    user_id = telegram_user.id

    if user_id in user_cache:
        return user_cache[user_id]

    user_data = await load_user(user_id)

    if not user_data:
        await register_user(
            user_id,
            telegram_user.first_name,
            telegram_user.language_code or "en",
        )

        user_data = {
            "user_id": user_id,
            "display_name": telegram_user.first_name,
            "language": telegram_user.language_code or "en",
        }

        user_cache[user_id] = user_data

        return user_data
    else:
        user_cache[user_id] = user_data
        return user_data
