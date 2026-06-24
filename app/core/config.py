from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    gemini_api_key: str
    api_key: str
    tavily_api_key: str
    gemini_model: str = "gemini-2.5-flash"
    agent_workspace: Path = Path("./workspace")
    max_agent_iterations: int = 10
    log_level: str = "INFO"

    @property
    def api_keys(self) -> set[str]:
        """Valid endpoint API keys.

        ``API_KEY`` may hold a single key or a comma-separated list of keys.
        Surrounding whitespace and trailing/empty entries are ignored, so
        values like ``"key1, key2,"`` are accepted.
        """
        if not self.api_key:
            return set()
        return {key.strip() for key in self.api_key.split(",") if key.strip()}


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
