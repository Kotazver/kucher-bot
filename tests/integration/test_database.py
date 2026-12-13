import aiosqlite
import pytest
import pytest_asyncio

from src.database.connection import init_db


@pytest_asyncio.fixture
async def database(tmp_path):
    db_path = tmp_path / "test.db"
    await init_db(db_path)
    async with aiosqlite.connect(db_path) as connection:
        yield connection


@pytest.mark.asyncio
async def test_init_db_creates_tables(database):
    async with database.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
    """) as cursor:
        rows = await cursor.fetchall()
        table_names = {row[0] for row in rows}

        assert {"users", "videos"} <= table_names
