import logging

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, InputMediaVideo, Message

from src.bot.keyboards.video import video_selector
from src.config.constants import MAX_TITLE_LENGTH
from src.database.video import get_video, get_videos, save_video
from src.services.clean_chat import Cleaner
from src.services.i18n import translate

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

    await message.reply(translate("video_success", user["language"]))
    await state.clear()


@router.message(VideoUploadForm.waiting_for_video)
async def receive_video_fail(message: Message, user: dict) -> None:
    await message.reply(translate("request_video", user["language"]))


@router.message(VideoUploadForm.waiting_for_title)
async def receive_video_title_fail(message: Message, user: dict) -> None:
    await message.reply(translate("request_title", user["language"]))


class SelectingVideoState(StatesGroup):
    watching_videos = State()


@router.message(Command("myvids"))
async def check_my_videos(
    message: Message, state: FSMContext, user: dict, cleaner: Cleaner
) -> None:
    await state.clear()
    await cleaner.delete(user["user_id"], "myvids")

    videos = await get_videos(user["user_id"])

    if not videos:
        await message.reply(translate("no_videos_loaded_fallback", user["language"]))
        return

    temp_msg = await message.answer(
        translate("select_video", user["language"]), reply_markup=video_selector(videos)
    )

    cleaner.track(user["user_id"], "myvids", temp_msg.message_id)

    await state.set_state(SelectingVideoState.watching_videos)


@router.callback_query(SelectingVideoState.watching_videos, F.data.startswith("video:"))
async def handle_videos_selector(
    callback: CallbackQuery, state: FSMContext, user: dict
) -> None:
    try:
        db_video_id = int(callback.data[6:])
    except ValueError:
        await callback.answer("Invalid video ID")
        return

    if db_video_id <= 0:
        await callback.answer("Invalid video ID")
        return

    selected_video = await state.get_data()

    selected_video_id = selected_video.get("selected_video_id")
    if selected_video_id and db_video_id == selected_video_id:
        await callback.answer(
            translate("video_is_already_selected_fallback", user["language"])
        )
        return

    video = await get_video(db_video_id)

    if not video:
        await callback.answer("Can't get video :(")
        return

    await callback.message.edit_media(
        InputMediaVideo(
            media=video["file_id"],
            caption=video["title"],
        ),
        reply_markup=callback.message.reply_markup,
    )

    await state.update_data(selected_video_id=db_video_id)

    await callback.answer(video["title"])
