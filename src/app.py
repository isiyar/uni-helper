import asyncio
import logging
import time
from collections import Counter

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from src.handlers.routers import include_routers
from src.settings import Settings


async def main():
    settings = Settings()
    logging.basicConfig(
        level=settings.logging.level,
        format="%(filename)s:%(lineno)d #%(levelname)-8s [%(asctime)s] - %(name)s - %(message)s",
        filename="uni-helper.log",
        filemode="a",
    )

    dp = Dispatcher()

    bot = Bot(
        token=settings.bot.token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    bot.command_counter = Counter()  # pyright: ignore[reportAttributeAccessIssue]
    bot.start_time = time.time()  # pyright: ignore[reportAttributeAccessIssue]

    include_routers(dp)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
