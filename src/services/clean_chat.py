from aiogram.client.bot import Bot
from aiogram.exceptions import TelegramBadRequest


class Cleaner:
    def __init__(self, bot: Bot):
        self.bot = bot
        self.temp_messages = {}

    def track(self, chat_id, message_id):
        if not self.temp_messages.get(chat_id):
            self.temp_messages[chat_id] = set()

        self.temp_messages[chat_id].add(message_id)

    def untrack(self, chat_id, message_id):
        if not self.temp_messages.get(chat_id):
            return

        if message_id in self.temp_messages[chat_id]:
            self.temp_messages[chat_id].discard(message_id)

        if self.temp_messages[chat_id] == set():
            self.temp_messages.pop(chat_id)

    async def delete(self, chat_id):
        if not self.temp_messages.get(chat_id):
            return

        message_set = self.temp_messages[chat_id].copy()
        for message_id in message_set:
            try:
                await self.bot.delete_message(chat_id, message_id)
            except TelegramBadRequest as err:
                if "message to delete not found" not in str(err):
                    return

            self.temp_messages[chat_id].discard(message_id)

        self.temp_messages.pop(chat_id)
