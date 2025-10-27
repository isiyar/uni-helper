from aiogram import Bot, F, Router
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message

from src.services.todo import TodoService
from src.settings import Settings
from src.utils.todo import send_todo_list

router = Router()


@router.message(Command("todo"))
async def todo_handler(msg: Message, bot: Bot):
    settings = Settings()
    todo_service = TodoService(settings.bot.data_file)
    bot.command_counter["todo"] += 1  # pyright: ignore[reportAttributeAccessIssue]

    args = msg.text.split()  # pyright: ignore[reportOptionalMemberAccess]
    if len(args) == 1:
        help_text = (
            "📋 <b>Использование:</b>\n"
            "/todo add &lt;текст&gt; — добавить задачу\n"
            "/todo list — показать список задач\n"
            "/todo done &lt;id&gt; — отметить выполненной"
        )
        return await msg.answer(help_text)

    subcmd = args[1].lower()
    user_id = msg.from_user.id  # pyright: ignore[reportOptionalMemberAccess]

    if subcmd == "add":
        if len(args) < 3:
            return await msg.answer(
                "⚠️ Укажи текст задачи: /todo add купить хлеб"
            )
        todo = todo_service.add(user_id, args[2])
        await msg.answer(
            f"✅ Задача добавлена (id=<code>{todo['id']}</code>):\n{todo['text']}"
        )

    elif subcmd == "list":
        await send_todo_list(bot, msg.chat.id, user_id, page=1)

    elif subcmd == "done":
        if len(args) < 3 or not args[2].isdigit():
            return await msg.answer("⚠️ Укажи ID задачи: /todo done 3")
        todo_id = int(args[2])
        if todo_service.mark_done(user_id, todo_id):
            await msg.answer(
                f"✅ Задача <code>{todo_id}</code> отмечена как выполненная!"
            )
        else:
            await msg.answer(
                f"❌ Задача с ID <code>{todo_id}</code> не найдена."
            )

    else:
        await msg.answer("❌ Неизвестная подкоманда. Используй /todo help")


@router.callback_query(F.data.startswith("todo_page:"))
async def todo_page_callback(callback: CallbackQuery, bot: Bot):
    page = int(
        callback.data.split(":")[1]  # pyright: ignore[reportOptionalMemberAccess]
    )
    if callback.message and callback.message.chat:
        await send_todo_list(
            bot, callback.message.chat.id, callback.from_user.id, page
        )  # pyright: ignore[reportGeneralTypeIssues]
    await callback.answer()
