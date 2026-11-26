from aiogram.client.bot import Bot
from aiogram.exceptions import TelegramBadRequest


class Cleaner:
    def __init__(self, bot: Bot):
        self.bot = bot
        self.temp_messages = {}

    def track(self, chat_id, message_key, message_id):
        if not self.temp_messages.get(chat_id):
            self.temp_messages[chat_id] = {}

        self.temp_messages[chat_id][message_key] = message_id

    def untrack(self, chat_id, message_key):
        if not self.temp_messages.get(chat_id):
            return

        self.temp_messages[chat_id].pop(message_key, None)

        if self.temp_messages[chat_id] == {}:
            self.temp_messages.pop(chat_id)
            

    async def delete(self, chat_id, message_key):
        chat_messages = self.temp_messages.get(chat_id)
        if not chat_messages:
            return

        message_id = chat_messages.get(message_key)
        if not message_id:
            return

        try:
            await self.bot.delete_message(chat_id, message_id)
        except TelegramBadRequest:
            self.temp_messages[chat_id].pop(message_key)
        else:
            self.temp_messages[chat_id].pop(message_key)