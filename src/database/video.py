import logging
import time
import aiosqlite

from src.config.constants import DATABASE_PATH

logger = logging.getLogger(__name__)


async def save_video(user_id: int, file_id: str, title: str) -> None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("PRAGMA foreign_keys = ON;")

        await db.execute(
            """
            INSERT INTO videos (user_id, file_id, title, created_at)
            VALUES (?,?,?,?)
            """,
            (user_id, file_id, title, int(time.time())),
        )

        await db.commit()

        logger.info("New video '%s' by %s", title, user_id)


async def get_video(video_id: int) -> aiosqlite.Row | None:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row

        async with db.execute(
            """
            SELECT file_id, title, created_at FROM videos
            WHERE id = ?
            """,
            (video_id,),
        ) as cursor:
            return await cursor.fetchone()


async def get_videos(user_id: int) -> list:
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row
        async with db.execute(
            """
            SELECT id, file_id, title, created_at FROM videos
            WHERE user_id = ?
            ORDER BY created_at DESC
            """,
            (user_id,),
        ) as cursor:
            return await cursor.fetchall()
