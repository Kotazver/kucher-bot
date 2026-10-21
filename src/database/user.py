import aiosqlite
from src.config.constants import DATABASE_PATH


async def load_user(user_id) -> aiosqlite.Row or None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row

        async with db.execute(
            "SELECT * FROM users WHERE user_id = ?", (user_id,)
        ) as cursor:
            row = await cursor.fetchone()

            if row:
                return row
