"""Tests for the bring-your-own-key credential override (no network calls)."""

from termsheet_agent.llm import get_model, model_label, use_credentials


def test_override_changes_active_model_label():
    with use_credentials("openai", "sk-test"):
        assert model_label() == "openai:gpt-4.1"


def test_override_is_reset_on_exit():
    before = model_label()
    with use_credentials("anthropic", "sk-test"):
        pass
    assert model_label() == before, "credential override must not leak past the context"


def test_blank_key_is_a_no_op():
    before = model_label()
    with use_credentials("openai", ""):
        # Falsy key => no override => configured provider still active.
        assert model_label() == before


def test_override_builds_litellm_model_with_given_provider():
    from agents.extensions.models.litellm_model import LitellmModel

    with use_credentials("anthropic", "sk-test-123"):
        model = get_model()
    assert isinstance(model, LitellmModel)
    assert "anthropic/" in model.model
