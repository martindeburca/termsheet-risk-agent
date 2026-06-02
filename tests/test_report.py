from termsheet_agent.report import to_latex, to_markdown
from termsheet_agent.schemas import (
    CriticReview,
    PricingModel,
    ProductClassification,
    RiskAssessment,
    RiskFinding,
    Severity,
    TermSheet,
    TermSheetReport,
)


def _sample_report() -> TermSheetReport:
    return TermSheetReport(
        term_sheet=TermSheet(
            product_name="Worst-of Autocallable Note",
            issuer="Example Bank",
            underlyings=["Alpha AG", "Beta SA"],
            payoff_description="Quarterly contingent coupon with autocall & 60% knock-in.",
        ),
        classification=ProductClassification(
            product_family="autocallable note",
            asset_class="equity",
            required_model=PricingModel.local_stochastic_vol,
            alternative_models=[PricingModel.stochastic_vol_heston],
            rationale="Forward-skew sensitive; needs stochastic-vol dynamics.",
            confidence=0.8,
        ),
        risk_assessment=RiskAssessment(
            model_assumptions=["Diffusive spot", "Stochastic variance"],
            calibration_instruments=["Vanilla smile per name"],
            risks_not_in_model=[
                RiskFinding(
                    name="Correlation risk",
                    category="correlation",
                    severity=Severity.high,
                    description="Worst-of is short correlation; 100% & rising in stress.",
                    citation="multi_asset_correlation.md",
                )
            ],
            suggested_stress_scenarios=["Bump correlation to 0.95"],
            summary="Adequate marginals; correlation and vol-of-vol are the live risks.",
        ),
        critic_review=CriticReview(passed=True, notes=["Looks complete."]),
        model_label="anthropic:claude-sonnet-4-6",
    )


def test_to_markdown_contains_key_sections():
    md = to_markdown(_sample_report())
    assert "# Term-Sheet Risk Report" in md
    assert "Classification" in md
    assert "Risks not in model" in md
    assert "Correlation risk" in md
    assert "local_stochastic_vol" in md


def test_to_latex_escapes_special_chars():
    report = _sample_report()
    report.term_sheet.payoff_description = "Coupon 6% & 100% barrier_level"
    tex = to_latex(report)
    assert r"6\%" in tex
    assert r"\&" in tex
    assert r"barrier\_level" in tex
    # Enum values contain underscores; they must be escaped inside \texttt{} or pdflatex fails.
    assert r"local\_stochastic\_vol" in tex
    assert "local_stochastic_vol" not in tex
    # Confidence percent must be an escaped \% (a bare % is a LaTeX comment).
    assert r"80\%" in tex
    assert tex.strip().endswith(r"\end{document}")
