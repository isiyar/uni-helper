from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from src.utils.rate import fetch_rates

router = Router()


@router.message(Command("rate"))
async def cmd_rate(msg: Message):
    args = msg.text.split()  # pyright: ignore[reportOptionalMemberAccess]
    if len(args) < 3:
        return await msg.answer(
            "⚠️ Использование:\n/rate <BASE> <SYM1,SYM2,...>\nПример: /rate USD EUR,RUB",
        )
    base = args[1].upper()
    symbols = [s.strip().upper() for s in args[2].split(",") if s.strip()]
    if not symbols:
        return await msg.answer("⚠️ Укажи хотя бы одну валюту.")
    try:
        rates = await fetch_rates(base, symbols)  # pyright: ignore[reportGeneralTypeIssues]
    except Exception as e:
        return await msg.answer(f"❌ Ошибка при получении курсов: {e!s}")

    if not rates:
        return await msg.answer(
            "❌ Невозможно получить курсы для указанных валют."
        )
    lines = [f"💱 Курсы для <b>{base}</b>:"]
    for sym, value in rates.items():
        lines.append(f"<b>{sym}</b>: {value:.4f}")
    await msg.answer("\n".join(lines))
