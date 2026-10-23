import logging

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message

from src.config.constants import MAX_TITLE_LENGTH
from src.database.video import save_video
from src.services.i18n import translate
from src.services.user_service import ensure_user

router = Router(name=__name__)

logger = logging.getLogger(__name__)


class VideoUploadForm(StatesGroup):
    waiting_for_video = State()
    waiting_for_title = State()


@router.message(Command("upload"))
async def start_uploading(message: Message, state: FSMContext, user: dict) -> None:
    await message.reply(translate("request_video", user["language"]))
    await state.set_state(VideoUploadForm.waiting_for_video)


@router.message(VideoUploadForm.waiting_for_video, F.video)
async def receive_video(message: Message, state: FSMContext, user: dict) -> None:
    await state.update_data(video_file_id=message.video.file_id)
    await state.set_state(VideoUploadForm.waiting_for_title)
    await message.reply(translate("request_title", user["language"]))


@router.message(VideoUploadForm.waiting_for_title, F.text)
async def receive_video_title(message: Message, state: FSMContext, user: dict) -> None:
    if len(message.text) > MAX_TITLE_LENGTH:
        await message.reply(
            translate("title_length_fallback", user["language"]).format(
                MAX_TITLE_LENGTH=MAX_TITLE_LENGTH
            )
        )
        return
    await state.update_data(video_title=message.text)

    data = await state.get_data()

    await save_video(message.from_user.id, data["video_file_id"], data["video_title"])

    logger.info(
        "User %s uploaded video with title %s",
        message.from_user.id,
        data["video_title"],
    )

    await message.reply("Success!")
    await state.clear()


@router.message(VideoUploadForm.waiting_for_video)
async def receive_video_fail(message: Message, user: dict) -> None:
    await message.reply(translate("request_video", user["language"]))


@router.message(VideoUploadForm.waiting_for_title)
async def receive_video_title_fail(message: Message, user: dict) -> None:
    await message.reply(translate("request_title", user["language"]))
