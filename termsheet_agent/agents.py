"""Risk + Critic agents and the end-to-end pipeline.

Pipeline: extract -> classify -> assess risk (RAG over the knowledge base via a tool) ->
critic review. Orchestrated with the OpenAI Agents SDK; Claude runs via the LiteLLM adapter
(see ``llm.get_model``).
"""

from __future__ import annotations

import asyncio

from agents import Agent, Runner, function_tool

from .classify import classify_product
from .extract import extract_termsheet
from .llm import get_model, model_label, use_credentials
from .rag import retrieve
from .schemas import (
    CriticReview,
    ProductClassification,
    RiskAssessment,
    TermSheet,
    TermSheetReport,
)


# --------------------------------------------------------------------------- #
# Knowledge-base tool (exposed to the Risk agent)
# --------------------------------------------------------------------------- #
@function_tool
def search_knowledge_base(query: str) -> str:
    """Search the pricing-model knowledge base for model assumptions, calibration
    instruments and risks-not-in-model relevant to ``query``. Returns the most relevant
    notes with their source filenames so they can be cited."""
    chunks = retrieve(query)
    if not chunks:
        return "No relevant knowledge-base entries found."
    blocks = [
        f"[source: {c.source} — {c.heading}]\n{c.text}" for c in chunks
    ]
    return "\n\n---\n\n".join(blocks)


# --------------------------------------------------------------------------- #
# Risk agent
# --------------------------------------------------------------------------- #
RISK_INSTRUCTIONS = """\
You are a model-validation quant assessing the risks of pricing a structured product with the
classified pricing model. You are given the term-sheet economics and the classification.

Process:
1. Use `search_knowledge_base` (one or more focused queries) to gather the assumptions,
   calibration instruments and known risks-not-in-model for the required model AND for the
   product family. Query for both, e.g. "Heston calibration instruments" and
   "autocallable forward skew risk".
2. Produce a RiskAssessment:
   - model_assumptions: the key assumptions the chosen model makes.
   - calibration_instruments: what the model is calibrated to.
   - risks_not_in_model: the material risks the model does NOT capture for THIS product.
     Make each finding specific to the product's features (barriers, autocall, multi-asset,
     callability, etc.), set a severity, and cite the knowledge-base source filename in
     `citation` when the finding draws on a retrieved note.
   - suggested_stress_scenarios: concrete stresses a validator would run.
   - summary: one validator-style paragraph.

Only assert risks you can justify from the product features and the retrieved knowledge.
"""


def build_risk_agent() -> Agent:
    return Agent(
        name="RiskAssessor",
        instructions=RISK_INSTRUCTIONS,
        model=get_model(),
        tools=[search_knowledge_base],
        output_type=RiskAssessment,
    )


async def assess_risks(term_sheet: TermSheet, classification: ProductClassification) -> RiskAssessment:
    payload = (
        f"Term-sheet economics (JSON):\n{term_sheet.model_dump_json(indent=2)}\n\n"
        f"Classification (JSON):\n{classification.model_dump_json(indent=2)}"
    )
    result = await Runner.run(build_risk_agent(), input=payload)
    return result.final_output


# --------------------------------------------------------------------------- #
# Critic agent
# --------------------------------------------------------------------------- #
CRITIC_INSTRUCTIONS = """\
You are a senior validator reviewing a junior's risk assessment of a structured product.
Given the term sheet, the classification and the risk assessment, judge whether the
assessment is well-supported and reasonably complete.

- unsupported_claims: findings not justified by the product features or that look generic.
- missing_risks: standard risks for this product family / model that were omitted.
- notes: brief reviewer comments.
- passed: true only if there are no unsupported claims and no material missing risks.

Be concise and specific; do not rewrite the assessment.
"""


def build_critic_agent() -> Agent:
    return Agent(
        name="Critic",
        instructions=CRITIC_INSTRUCTIONS,
        model=get_model(),
        output_type=CriticReview,
    )


async def review(
    term_sheet: TermSheet,
    classification: ProductClassification,
    assessment: RiskAssessment,
) -> CriticReview:
    payload = (
        f"Term sheet:\n{term_sheet.model_dump_json(indent=2)}\n\n"
        f"Classification:\n{classification.model_dump_json(indent=2)}\n\n"
        f"Risk assessment:\n{assessment.model_dump_json(indent=2)}"
    )
    result = await Runner.run(build_critic_agent(), input=payload)
    return result.final_output


# --------------------------------------------------------------------------- #
# Orchestration
# --------------------------------------------------------------------------- #
async def run_pipeline(
    text: str,
    *,
    run_critic: bool = True,
    provider: str | None = None,
    api_key: str | None = None,
) -> TermSheetReport:
    """Run extract -> classify -> assess -> (critic) and return the assembled report.

    If ``api_key`` is given, LLM calls use it (for ``provider``) for this request only,
    overriding the configured environment credentials.
    """
    with use_credentials(provider, api_key):
        term_sheet = await extract_termsheet(text)
        classification = await classify_product(term_sheet)
        assessment = await assess_risks(term_sheet, classification)
        critic = await review(term_sheet, classification, assessment) if run_critic else None
        return TermSheetReport(
            term_sheet=term_sheet,
            classification=classification,
            risk_assessment=assessment,
            critic_review=critic,
            model_label=model_label(),
        )


def run_pipeline_sync(
    text: str,
    *,
    run_critic: bool = True,
    provider: str | None = None,
    api_key: str | None = None,
) -> TermSheetReport:
    """Synchronous wrapper for use from the Gradio UI / scripts."""
    return asyncio.run(
        run_pipeline(text, run_critic=run_critic, provider=provider, api_key=api_key)
    )
