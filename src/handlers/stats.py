import time
from datetime import timedelta

from aiogram import Bot, Router
from aiogram.filters import Command
from aiogram.types import Message

from src.services.todo import TodoService
from src.settings import Settings

router = Router()


@router.message(Command("stats"))
async def stats_handler(msg: Message, bot: Bot):
    settings = Settings()
    todo_service = TodoService(settings.bot.data_file)
    bot.command_counter["stats"] += 1  # pyright: ignore[reportAttributeAccessIssue]

    uptime_sec = int(time.time() - bot.start_time)  # pyright: ignore[reportAttributeAccessIssue]
    uptime_str = str(timedelta(seconds=uptime_sec))

    users = todo_service.count_users()
    file_size = todo_service.file_size_kb()

    stats_lines = [
        "<b>📊 Статистика бота:</b>",
        f"⏱ Аптайм: <code>{uptime_str}</code>",
        f"👤 Уникальных пользователей: <b>{users}</b>",
        f"💾 Размер файла: <code>{file_size:.1f} КБ</code>",
        "",
        "<b>📈 Команды:</b>",
    ]

    if bot.command_counter:  # pyright: ignore[reportAttributeAccessIssue]
        for cmd, count in bot.command_counter.most_common():  # pyright: ignore[reportAttributeAccessIssue]
            stats_lines.append(f"• <code>{cmd}</code>: {count}")
    else:
        stats_lines.append("— пока нет данных")

    await msg.answer("\n".join(stats_lines), parse_mode="HTML")
