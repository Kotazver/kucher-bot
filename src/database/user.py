import logging
import aiosqlite
from src.config.constants import DATABASE_PATH

logger = logging.getLogger(__name__)


async def register_user(user_id: int, display_name: str, language: str) -> None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(
            "INSERT INTO users (user_id, display_name, language) VALUES (?, ?, ?)",
            (user_id, display_name, language),
        )

        await db.commit()

        logger.info("New user: %s with user id %s", display_name, user_id)


async def load_user(user_id: int) -> aiosqlite.Row or None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row

        async with db.execute(
            "SELECT * FROM users WHERE user_id = ?", (user_id,)
        ) as cursor:
            row = await cursor.fetchone()

            if not row:
                return

            data = {
                "user_id": row["user_id"],
                "display_name": row["display_name"],
                "language": row["language"],
            }

            if row:
                return data

                logger.info("User %s has been loaded from database", user_id)
