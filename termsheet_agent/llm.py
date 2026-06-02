"""Thin provider layer.

Returns a model handle suitable for the OpenAI Agents SDK ``Agent(model=...)`` argument.

- ``anthropic`` (default): a ``LitellmModel`` pointing at the configured Claude model.
- ``openai``: a ``LitellmModel`` when a key is available, else the bare model-name string
  (the Agents SDK then uses the ambient ``OPENAI_API_KEY``).

Credentials normally come from ``config.Settings`` (the environment / ``.env``). For a shared
deployment, a per-request "bring-your-own-key" override can be set with ``use_credentials``;
it is scoped with a context variable and reset on exit so a key never leaks between requests.
"""

from __future__ import annotations

import contextvars
from contextlib import contextmanager
from typing import Any

from .config import get_settings

# Per-request override: None, or {"provider": str | None, "api_key": str}.
_override: contextvars.ContextVar[dict | None] = contextvars.ContextVar("llm_override", default=None)


@contextmanager
def use_credentials(provider: str | None, api_key: str | None):
    """Temporarily route LLM calls through ``api_key`` (for the given provider).

    A falsy ``api_key`` is a no-op (the configured environment credentials are used).
    The override is reset on exit, so concurrent / subsequent requests are unaffected.
    """
    payload = {"provider": provider, "api_key": api_key} if api_key else None
    token = _override.set(payload)
    try:
        yield
    finally:
        _override.reset(token)


def _active() -> tuple[str, str | None, str]:
    """Resolve (provider, api_key, model) from any active override, else from settings."""
    settings = get_settings()
    override = _override.get()
    if override:
        provider = override["provider"] or settings.provider
        api_key = override["api_key"]
    else:
        provider = settings.provider
        api_key = settings.anthropic_api_key if provider == "anthropic" else settings.openai_api_key
    model = settings.anthropic_model if provider == "anthropic" else settings.openai_model
    return provider, api_key, model


def get_model() -> Any:
    """Return the model handle for the active provider / credentials."""
    provider, api_key, model = _active()

    if provider == "anthropic":
        from agents.extensions.models.litellm_model import LitellmModel

        return LitellmModel(model=f"anthropic/{model}", api_key=api_key)

    # OpenAI: route through LiteLLM when we hold an explicit key, otherwise let the
    # Agents SDK use its default client / ambient OPENAI_API_KEY.
    if api_key:
        from agents.extensions.models.litellm_model import LitellmModel

        return LitellmModel(model=f"openai/{model}", api_key=api_key)
    return model


def model_label() -> str:
    """Human-readable description of the active model, for the UI / reports."""
    provider, _, model = _active()
    return f"{provider}:{model}"
