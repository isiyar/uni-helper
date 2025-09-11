from typing import Literal

from pydantic_settings import BaseSettings
from pydantic import Field, PostgresDsn


class LoggingSettings(BaseSettings):
    level: Literal[
        "DEBUG",
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL",
    ] = Field(alias="LOG_LEVEL")


class PostgresSettings(BaseSettings):
    username: str = Field(alias="POSTGRES_USER")
    password: str = Field(alias="POSTGRES_PASSWORD")
    host: str = Field(alias="POSTGRES_HOST")
    port: int = Field(alias="POSTGRES_PORT")
    path: str = Field(alias="POSTGRES_DB")

    @property
    def database_dsn(self) -> str:
        return str(
            PostgresDsn.build(
                scheme="postgresql+asyncpg",
                username=self.username,
                password=self.password,
                host=self.host,
                port=self.port,
                path=self.path,
            )
        )


class RedisSettings(BaseSettings):
    host: str = Field(alias="REDIS_HOST")
    port: int = Field(alias="REDIS_PORT")


class BotSettings(BaseSettings):
    token: str = Field(alias="BOT_TOKEN")


class SqlaSettings(BaseSettings):
    echo: bool = Field(alias="SQLA_ECHO", default=False)
    pool_size: int = Field(alias="SQLA_POOL_SIZE", default=15)
    max_overflow: int = Field(alias="SQLA_MAX_OVERFLOW", default=15)


class DatabaseSettings:
    postgres: PostgresSettings
    sqla: SqlaSettings


class Settings:
    bot: BotSettings
    redis: RedisSettings
    logging: LoggingSettings
    database: DatabaseSettings

    @staticmethod
    def load_settings() -> "Settings":
        settings = Settings()
        settings.bot = BotSettings() # pyright: ignore[reportCallIssue]
        settings.redis = RedisSettings() # pyright: ignore[reportCallIssue]
        settings.logging = LoggingSettings() # pyright: ignore[reportCallIssue]
        settings.database = DatabaseSettings()
        settings.database.postgres = PostgresSettings() # pyright: ignore[reportCallIssue]
        settings.database.sqla = SqlaSettings()
        return settings
