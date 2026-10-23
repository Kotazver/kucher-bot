from aiogram.types import Message

from src.services.cache import user_cache
from src.database.user import load_user, register_user


async def ensure_user(message: Message) -> dict:
    user_id = message.from_user.id

    if user_id in user_cache:
        return user_cache[user_id]

    user_data = await load_user(user_id)

    if not user_data:
        await register_user(
            user_id,
            message.from_user.first_name,
            message.from_user.language_code or "en",
        )

        user_data = {
            "user_id": user_id,
            "display_name": message.from_user.first_name,
            "language": message.from_user.language_code or "en",
        }

        user_cache[user_id] = user_data

        return user_data
    else:
        user_cache[user_id] = user_data
        return user_data
