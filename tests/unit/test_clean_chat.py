from unittest.mock import AsyncMock, Mock

import pytest

from src.services.clean_chat import Cleaner


@pytest.fixture
def bot():
    fake_bot = Mock()
    fake_bot.delete_message = AsyncMock()

    return fake_bot


@pytest.fixture
def cleaner(bot):
    return Cleaner(bot)


def test_cleaner_track_tracks_message(cleaner):
    cleaner.track(42, 100)
    assert 42 in cleaner.temp_messages


def test_cleaner_untracks_message(cleaner):
    cleaner.track(42, 100)
    cleaner.untrack(42, 100)

    assert 42 not in cleaner.temp_messages


@pytest.mark.asyncio
async def test_cleaner_deletes_tracked_message(cleaner, bot):
    cleaner.track(42, 100)

    await cleaner.delete(42)

    bot.delete_message.assert_awaited_once_with(42, 100)
    assert 42 not in cleaner.temp_messages
