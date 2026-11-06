from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup


def video_selector(videos: list) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    for i in videos:
        builder.button(text=i["title"], callback_data=f"video:{i['id']}")

    builder.adjust(3)
    return builder.as_markup()
