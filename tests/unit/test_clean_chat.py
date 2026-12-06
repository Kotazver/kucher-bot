from unittest.mock import AsyncMock, Mock

import pytest

from src.services.clean_chat import Cleaner


@pytest.mark.asyncio
async def test_cleaner_deletes_tracked_message():
    fake_bot = Mock()
    fake_bot.delete_message = AsyncMock()

    cleaner = Cleaner(fake_bot)
    cleaner.track(42, 100)

    await cleaner.delete(42)

    fake_bot.delete_message.assert_awaited_once_with(42, 100)
    assert 42 not in cleaner.temp_messages
