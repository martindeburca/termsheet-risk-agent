"""Extractor agent: raw term-sheet text -> structured ``TermSheet``."""

from __future__ import annotations

from agents import Agent, Runner

from .llm import get_model
from .schemas import TermSheet

INSTRUCTIONS = """\
You are a derivatives documentation analyst. Read the structured-product term sheet text
and extract its economics into the required schema.

Rules:
- Extract only what is stated. Do not infer values that are not present — leave fields null
  and lists empty rather than guessing.
- Preserve figures and levels verbatim as written (e.g. "70% of the Initial Level"), do not
  convert or normalise them.
- Summarise the payoff in plain language in `payoff_description`.
- Capture every barrier (knock-in, knock-out, autocall trigger, coupon barrier) you find.
"""


def build_extractor() -> Agent:
    return Agent(
        name="Extractor",
        instructions=INSTRUCTIONS,
        model=get_model(),
        output_type=TermSheet,
    )


async def extract_termsheet(text: str) -> TermSheet:
    result = await Runner.run(build_extractor(), input=text)
    return result.final_output
