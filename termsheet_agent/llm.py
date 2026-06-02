"""Thin provider layer.

Returns a model handle suitable for the OpenAI Agents SDK ``Agent(model=...)`` argument.

- ``anthropic`` (default): a ``LitellmModel`` pointing at the configured Claude model.
  LiteLLM reads ``ANTHROPIC_API_KEY`` from the environment, and we also pass it explicitly.
- ``openai``: the bare model-name string; the Agents SDK runs it on OpenAI natively.

Keeping this behind one function means swapping providers is a config change, not a code
change — see ``config.Settings.provider``.
"""

from __future__ import annotations

from typing import Any

from .config import get_settings


def get_model() -> Any:
    """Return the model handle for the configured provider."""
    settings = get_settings()

    if settings.provider == "anthropic":
        # Imported lazily so the package imports cleanly even if the litellm extra
        # is not installed (e.g. when only running schema/ingest unit tests).
        from agents.extensions.models.litellm_model import LitellmModel

        return LitellmModel(
            model=f"anthropic/{settings.anthropic_model}",
            api_key=settings.anthropic_api_key,
        )

    # OpenAI: the Agents SDK accepts the model name string directly.
    return settings.openai_model


def model_label() -> str:
    """Human-readable description of the active model, for the UI / reports."""
    settings = get_settings()
    if settings.provider == "anthropic":
        return f"anthropic:{settings.anthropic_model}"
    return f"openai:{settings.openai_model}"
