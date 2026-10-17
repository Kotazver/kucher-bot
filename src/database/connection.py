from pathlib import Path
import aiosqlite
from src.config.constants import DATABASE_PATH


async def init_db() -> None:
    DATABASE_PATH.parent.mkdir(exist_ok=True)

    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS videos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            file_id TEXT NOT NULL,
            title TEXT NOT NULL,
            created_at INTEGER NOT NULL
            )
            """
        )

        await db.commit()
