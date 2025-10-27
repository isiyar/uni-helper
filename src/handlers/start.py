from aiogram import Bot, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from src.services.todo import TodoService
from src.settings import Settings

router = Router()


@router.message(CommandStart())
async def command_start_handler(msg: Message, bot: Bot, state: FSMContext):
    await state.clear()
    bot.command_counter["start"] += 1  # pyright: ignore[reportAttributeAccessIssue]
    settings = Settings()
    todo_service = TodoService(settings.bot.data_file)
    todo_service.add_user_if_not_exists(
        msg.from_user.id
    )  # pyright: ignore[reportOptionalMemberAccess]
    await msg.answer(
        text="👋 Привет! Я бот-помощник Uni-Helper\n\nДля того, чтобы узнать, что я умею - /help"
    )


@router.message(Command("help"))
async def command_help_handler(msg: Message, bot: Bot, state: FSMContext):
    await state.clear()
    bot.command_counter["help"] += 1  # pyright: ignore[reportAttributeAccessIssue]
    await msg.answer(
        text="📋 Вот что я умею:\n/todo — создавай задачи и отслеживай их выполнение\n/weather <code>город</code> — погода по городу\n/rate <code>BASE</code> <code>SYM1,SYM2,...</code> — курсы валют\n/fileinfo — обработка файла/медиа\n/stats — служебная/админская"
    )
