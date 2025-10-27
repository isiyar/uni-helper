from aiogram import Bot
from aiogram.utils.keyboard import InlineKeyboardBuilder

from src.services.todo import TodoService
from src.settings import Settings


def todos_keyboard(page: int, total_pages: int):
    kb = InlineKeyboardBuilder()
    if page > 1:
        kb.button(text="⬅️ Назад", callback_data=f"todo_page:{page - 1}")
    if page < total_pages:
        kb.button(text="➡️ Вперёд", callback_data=f"todo_page:{page + 1}")
    return kb.as_markup()


async def send_todo_list(bot: Bot, chat_id: int, user_id: int, page: int = 1):
    settings = Settings()
    todo_service = TodoService(settings.bot.data_file)
    todos = todo_service.list(user_id)
    if not todos:
        await bot.send_message(chat_id, "📭 У тебя пока нет задач.")
        return

    limit = 10
    total_pages = max(1, (len(todos) + limit - 1) // limit)
    page = max(1, min(page, total_pages))
    start, end = (page - 1) * limit, page * limit

    lines = [f"📋 <b>Твои задачи (стр. {page}/{total_pages}):</b>"]
    for task in todos[start:end]:
        status = "✅" if task["done"] else "🚫"
        lines.append(f"{status} <code>{task['id']}</code> — {task['text']}")
    text = "\n".join(lines)

    await bot.send_message(
        chat_id, text, reply_markup=todos_keyboard(page, total_pages)
    )
