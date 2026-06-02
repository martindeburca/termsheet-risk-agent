"""Pydantic models — the structured artefacts that flow through the pipeline.

These double as the ``output_type`` for the OpenAI Agents SDK agents, which forces the
model to emit validated JSON matching each schema.
"""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


# --------------------------------------------------------------------------- #
# Enumerations
# --------------------------------------------------------------------------- #
class PricingModel(str, Enum):
    """The pricing-model families the classifier can assign."""

    black_scholes = "black_scholes"
    local_vol = "local_vol"
    stochastic_vol_heston = "stochastic_vol_heston"
    local_stochastic_vol = "local_stochastic_vol"
    lgm_hull_white = "lgm_hull_white"
    multi_factor_rates = "multi_factor_rates"
    multi_asset_correlation = "multi_asset_correlation"
    jump_diffusion = "jump_diffusion"
    sabr = "sabr"
    libor_market_model = "libor_market_model"
    credit_intensity_copula = "credit_intensity_copula"
    convertible_bond = "convertible_bond"
    other = "other"


class Severity(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class BarrierKind(str, Enum):
    knock_in = "knock_in"
    knock_out = "knock_out"
    autocall = "autocall"
    coupon_barrier = "coupon_barrier"
    other = "other"


# --------------------------------------------------------------------------- #
# Extraction
# --------------------------------------------------------------------------- #
class Barrier(BaseModel):
    kind: BarrierKind
    level: str | None = Field(default=None, description="Barrier level, e.g. '70% of initial'.")
    direction: str | None = Field(default=None, description="up / down, if stated.")
    observation: str | None = Field(default=None, description="continuous / discrete / at maturity.")
    description: str | None = None


class TermSheet(BaseModel):
    """Economics extracted from the raw term-sheet text. Fields are optional because
    real term sheets vary; the extractor fills what it can find and leaves the rest null."""

    issuer: str | None = None
    product_name: str | None = None
    currency: str | None = None
    notional: str | None = Field(default=None, description="Notional / denomination as written.")
    trade_date: str | None = None
    issue_date: str | None = None
    maturity_date: str | None = None
    underlyings: list[str] = Field(default_factory=list, description="Underlying asset(s) / rate(s).")
    payoff_description: str | None = Field(default=None, description="Plain-language payoff summary.")
    barriers: list[Barrier] = Field(default_factory=list)
    coupon: str | None = Field(default=None, description="Coupon / interest description, if any.")
    autocall_feature: str | None = Field(default=None, description="Autocall trigger / schedule, if any.")
    observation_dates: list[str] = Field(default_factory=list)
    settlement: str | None = Field(default=None, description="Cash / physical, settlement mechanics.")
    day_count: str | None = None
    other_features: list[str] = Field(default_factory=list)


# --------------------------------------------------------------------------- #
# Classification
# --------------------------------------------------------------------------- #
class ProductClassification(BaseModel):
    product_family: str = Field(description="e.g. autocallable note, knock-out barrier option, TARN.")
    asset_class: str = Field(description="e.g. equity, rates, FX, hybrid.")
    required_model: PricingModel
    alternative_models: list[PricingModel] = Field(default_factory=list)
    rationale: str = Field(description="Why this product maps to this pricing model.")
    confidence: float = Field(ge=0.0, le=1.0)


# --------------------------------------------------------------------------- #
# Risk assessment
# --------------------------------------------------------------------------- #
class RiskFinding(BaseModel):
    name: str = Field(description="Short name, e.g. 'Forward skew / vol-of-vol risk'.")
    category: str = Field(description="e.g. volatility, correlation, rates, credit, numerical.")
    severity: Severity
    description: str = Field(description="What the risk is and why it bites this product.")
    citation: str | None = Field(default=None, description="Knowledge-base source the finding draws on.")


class RiskAssessment(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    model_assumptions: list[str] = Field(default_factory=list)
    calibration_instruments: list[str] = Field(default_factory=list)
    risks_not_in_model: list[RiskFinding] = Field(default_factory=list)
    suggested_stress_scenarios: list[str] = Field(default_factory=list)
    summary: str = Field(description="One-paragraph validator-style summary.")


class CriticReview(BaseModel):
    passed: bool = Field(description="True if the assessment is well-supported and reasonably complete.")
    unsupported_claims: list[str] = Field(default_factory=list)
    missing_risks: list[str] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)


# --------------------------------------------------------------------------- #
# Top-level report
# --------------------------------------------------------------------------- #
class TermSheetReport(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    term_sheet: TermSheet
    classification: ProductClassification
    risk_assessment: RiskAssessment
    critic_review: CriticReview | None = None
    model_label: str | None = Field(default=None, description="Which LLM produced this report.")
