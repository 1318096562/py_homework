"""应用配置：默认值 <- .env <- 环境变量 <- 显式覆盖。"""

from __future__ import annotations

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="PYH_",
        extra="ignore",
    )

    log_level: str = "INFO"
    log_file: Path | None = None
    data_dir: Path = Path(".")


def load_settings(**overrides: object) -> Settings:
    """加载配置，overrides 优先级最高（例如命令行参数）。"""
    settings = Settings()
    if overrides:
        settings = settings.model_copy(update=overrides)
    return settings
