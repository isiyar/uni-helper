from os import environ
from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()


class LoggingSettings(BaseModel):
    level: Literal[
        "DEBUG",
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL",
    ] = Field(alias="LOG_LEVEL")


class RedisSettings(BaseModel):
    host: str = Field(alias="REDIS_HOST")
    port: int = Field(alias="REDIS_PORT")


class BotSettings(BaseModel):
    token: str = Field(alias="BOT_TOKEN")
    redis_storage_num_db: int = Field(alias="BOT_REDIS_STORAGE_NUM_DB")
    data_file: str = Field(alias="DATA_FILE")
    access_key: str = Field(alias="ACCESS_KEY")


class Settings(BaseModel):
    logging: LoggingSettings = Field(
        default_factory=lambda: LoggingSettings(
            **environ  # pyright: ignore[reportArgumentType]
        )
    )
    bot: BotSettings = Field(
        default_factory=lambda: BotSettings(
            **environ  # pyright: ignore[reportArgumentType]
        )
    )
    redis: RedisSettings = Field(
        default_factory=lambda: RedisSettings(
            **environ  # pyright: ignore[reportArgumentType]
        )
    )
