import hashlib

import aiohttp
from aiogram import Bot, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from src.settings import Settings
from src.utils.states import FileinfoForm

router = Router()


@router.message(Command("fileinfo"))
async def command_fileinfo_handler(msg: Message, bot: Bot, state: FSMContext):
    await state.clear()
    bot.command_counter["fileinfo"] += 1  # pyright: ignore[reportAttributeAccessIssue]
    await msg.answer("Отправьте файл")
    await state.set_state(FileinfoForm.GET_FILE)


@router.message(FileinfoForm.GET_FILE)
async def get_fileinfo(msg: Message, bot: Bot, state: FSMContext):
    if msg.document:
        file = msg.document
        file_name = file.file_name
    elif msg.photo:
        file = msg.photo[-1]
        file_name = f"photo_{file.file_unique_id}.jpg"
    elif msg.video:
        file = msg.video
        file_name = file.file_name or f"video_{file.file_unique_id}.mp4"
    elif msg.audio:
        file = msg.audio
        file_name = file.file_name or f"audio_{file.file_unique_id}.mp3"
    elif msg.voice:
        file = msg.voice
        file_name = f"voice_{file.file_unique_id}.ogg"
    elif msg.sticker:
        file = msg.sticker
        file_name = f"sticker_{file.file_unique_id}.webp"
    else:
        await msg.answer(
            "❌ Пожалуйста, отправьте файл, фото, видео, аудио или стикер."
        )
        return

    settings = Settings()
    file_info = await bot.get_file(file.file_id)
    file_url = f"https://api.telegram.org/file/bot{settings.bot.token}/{file_info.file_path}"

    async with aiohttp.ClientSession() as session:
        async with session.get(file_url) as resp:
            data = await resp.read()

    file_size = len(data)
    sha256 = hashlib.sha256(data).hexdigest()

    text = f"📄 <b>Информация о файле:</b>\n\n• <b>Имя</b>: {file_name}\n\n• <b>Размер</b>: {file_size / 1024:.2f} КБ\n\n• <b>SHA-256</b>: {sha256}"

    await msg.answer(text)
    await state.clear()
