"""Runtime configuration.

Settings are read from the environment (and a local ``.env`` if present). The provider
layer (``llm.py``) keys off ``LLM_PROVIDER`` so Claude is the default but OpenAI can be
swapped in without code changes.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Repo root: termsheet_agent/config.py -> parents[1]
REPO_ROOT = Path(__file__).resolve().parents[1]


class Settings(BaseSettings):
    """Process-wide settings, populated from the environment / ``.env``."""

    model_config = SettingsConfigDict(
        env_file=str(REPO_ROOT / ".env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    provider: Literal["anthropic", "openai"] = Field(default="anthropic", alias="LLM_PROVIDER")

    anthropic_api_key: str | None = Field(default=None, alias="ANTHROPIC_API_KEY")
    anthropic_model: str = Field(default="claude-sonnet-4-6", alias="ANTHROPIC_MODEL")

    openai_api_key: str | None = Field(default=None, alias="OPENAI_API_KEY")
    openai_model: str = Field(default="gpt-4.1", alias="OPENAI_MODEL")

    embedding_model: str = Field(default="all-MiniLM-L6-v2", alias="EMBEDDING_MODEL")
    chroma_dir: str = Field(default=".chroma", alias="CHROMA_DIR")
    rag_top_k: int = Field(default=4, alias="RAG_TOP_K")

    # Deployment guardrails (used when the Space is public)
    app_username: str = Field(default="guest", alias="APP_USERNAME")
    app_password: str | None = Field(default=None, alias="APP_PASSWORD")
    max_input_chars: int = Field(default=20000, alias="MAX_INPUT_CHARS")

    @property
    def chroma_path(self) -> Path:
        p = Path(self.chroma_dir)
        return p if p.is_absolute() else REPO_ROOT / p

    @property
    def knowledge_dir(self) -> Path:
        return REPO_ROOT / "termsheet_agent" / "knowledge"

    def has_api_key(self) -> bool:
        """Whether a key for the selected provider is configured."""
        if self.provider == "anthropic":
            return bool(self.anthropic_api_key)
        return bool(self.openai_api_key)

    def gradio_auth(self) -> tuple[str, str] | None:
        """Gradio ``launch(auth=...)`` credentials, or None when no password is set.

        Set ``APP_PASSWORD`` (a Space secret) to require a login; ``APP_USERNAME`` defaults
        to "guest". With no password the app is open (fine for a private / invite-only Space)."""
        if self.app_password:
            return (self.app_username, self.app_password)
        return None


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
