"""End-to-end pipeline test. Skipped unless an API key for the configured provider is set,
since it makes live LLM calls."""

import pytest

from termsheet_agent.config import REPO_ROOT, get_settings
from termsheet_agent.ingest import load_termsheet

pytestmark = pytest.mark.skipif(
    not get_settings().has_api_key(),
    reason="no API key for the configured provider; set ANTHROPIC_API_KEY / OPENAI_API_KEY",
)

SAMPLE_DIR = REPO_ROOT / "data" / "sample_termsheets"


def test_pipeline_on_cms_spread():
    from termsheet_agent.agents import run_pipeline_sync

    text = load_termsheet(SAMPLE_DIR / "cms_spread_note.txt")
    report = run_pipeline_sync(text, run_critic=False)

    assert report.classification.product_family
    assert "spread" in report.classification.product_family.lower()
    assert report.risk_assessment.risks_not_in_model, "expected at least one risk finding"
