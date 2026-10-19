import aiosqlite
from src.config.constants import DATABASE_PATH


async def register_user(user_id: int, display_name: str, language: str) -> None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(
            "INSERT INTO users (user_id, display_name, language) VALUES (?, ?, ?)",
            (user_id, display_name, language),
        )

        await db.commit()
