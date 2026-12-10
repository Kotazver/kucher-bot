from unittest.mock import AsyncMock, Mock

import pytest
from aiogram.exceptions import TelegramBadRequest

from src.services.clean_chat import Cleaner


@pytest.fixture
def bot():
    fake_bot = Mock()
    fake_bot.delete_message = AsyncMock()

    return fake_bot


@pytest.fixture
def cleaner(bot):
    return Cleaner(bot)


def test_cleaner_tracks_message(cleaner):
    cleaner.track(42, 100)
    assert 42 in cleaner.temp_messages
    assert 100 in cleaner.temp_messages[42]


def test_cleaner_untracks_message(cleaner):
    cleaner.track(42, 100)
    cleaner.untrack(42, 100)

    assert 42 not in cleaner.temp_messages


def test_cleaner_untracks_unknown_message(cleaner):
    cleaner.track(42, 100)
    cleaner.untrack(42, 200)

    assert 100 in cleaner.temp_messages[42]


@pytest.mark.asyncio
async def test_cleaner_deletes_tracked_message(cleaner, bot):
    cleaner.track(42, 100)

    await cleaner.delete(42)

    bot.delete_message.assert_awaited_once_with(42, 100)
    assert 42 not in cleaner.temp_messages


@pytest.mark.asyncio
async def test_cleaner_deletes_all_tracked_messages(cleaner, bot):
    cleaner.track(42, 100)
    cleaner.track(42, 200)

    await cleaner.delete(42)

    bot.delete_message.assert_any_await(42, 100)
    bot.delete_message.assert_any_await(42, 200)

    assert bot.delete_message.await_count == 2
    assert 42 not in cleaner.temp_messages


@pytest.mark.asyncio
async def test_cleaner_ignores_missing_message(cleaner, bot):
    bot.delete_message.side_effect = TelegramBadRequest(
        Mock(), "Bad Request: message to delete not found"
    )

    cleaner.track(42, 100)

    await cleaner.delete(42)

    bot.delete_message.assert_awaited_once_with(42, 100)
    assert 42 not in cleaner.temp_messages


@pytest.mark.asyncio
async def test_celaner_does_nothing_for_unknown_chat(cleaner, bot):
    await cleaner.delete(42)

    bot.delete_message.assert_not_awaited()