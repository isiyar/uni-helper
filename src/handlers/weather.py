from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from src.utils.weather import get_coordinates, get_weather

router = Router()


@router.message(Command("weather"))
async def cmd_weather(msg: Message):
    parts = msg.text.split()  # pyright: ignore[reportOptionalMemberAccess]
    if len(parts) < 2:
        return await msg.answer("🌤 Укажи город: <code>/weather Москва</code>")
    city = parts[1].strip()
    try:
        coords = await get_coordinates(city)
        if not coords:
            return await msg.answer(f"❌ Не удалось найти город <b>{city}</b>.")
        weather = await get_weather(coords["lat"], coords["lon"])
        if not weather:
            return await msg.answer("⚠️ Не удалось получить данные о погоде.")
        t = weather["temperature_2m"]
        h = weather["relative_humidity_2m"]
        w = weather["wind_speed_10m"]
        text = (
            f"🌆 <b>{coords['name']}, {coords['country']}</b>\n"
            f"🌡 Температура: <b>{t}°C</b>\n"
            f"💧 Влажность: {h}%\n"
            f"💨 Ветер: {w} м/с"
        )
        await msg.answer(text)
    except Exception:
        await msg.answer("😔 Ошибка сети. Попробуй ещё раз через несколько секунд.")
