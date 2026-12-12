import aiosqlite
import pytest

from src.database.connection import init_db


@pytest.mark.asyncio
async def test_init_db_creates_tables(tmp_path):
    database_path = tmp_path / "test.db"
    await init_db(database_path)

    async with (
        aiosqlite.connect(database_path) as db,
        db.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
        """) as cursor,
    ):
        rows = await cursor.fetchall()

        table_names = {row[0] for row in rows}

        assert {"users", "videos"} <= table_names