from aiogram import Dispatcher

from src.handlers.fileinfo import router as fileinfo_router
from src.handlers.rate import router as rate_router
from src.handlers.start import router as start_router
from src.handlers.stats import router as stats_router
from src.handlers.todo import router as todo_router
from src.handlers.weather import router as weather_router


def include_routers(dp: Dispatcher):
    routers = [
        start_router,
        fileinfo_router,
        todo_router,
        stats_router,
        rate_router,
        weather_router,
    ]
    for router in routers:
        dp.include_router(router)
