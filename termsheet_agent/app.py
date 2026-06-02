"""Gradio UI — upload / paste / pick a term sheet, run the pipeline, view & download the report.

This module is the Hugging Face Spaces entry point (``app_file: termsheet_agent/app.py``).
"""

from __future__ import annotations

import tempfile
from pathlib import Path

import gradio as gr

from .agents import run_pipeline_sync
from .config import REPO_ROOT, get_settings
from .ingest import load_termsheet
from .report import to_markdown, to_pdf

SAMPLE_DIR = REPO_ROOT / "data" / "sample_termsheets"


def _sample_choices() -> list[str]:
    if not SAMPLE_DIR.exists():
        return []
    return sorted(p.name for p in SAMPLE_DIR.glob("*.txt"))


def _load_sample(name: str) -> str:
    if not name:
        return ""
    return load_termsheet(SAMPLE_DIR / name)


def _resolve_input(text: str, file_obj) -> str:
    if file_obj is not None:
        return load_termsheet(file_obj.name if hasattr(file_obj, "name") else file_obj)
    if text and text.strip():
        return text
    raise gr.Error("Provide a term sheet: paste text, upload a file, or load a sample.")


def analyze(text: str, file_obj, run_critic: bool):
    settings = get_settings()
    if not settings.has_api_key():
        raise gr.Error(
            f"No API key for provider '{settings.provider}'. Set it in .env "
            "(ANTHROPIC_API_KEY or OPENAI_API_KEY) before running."
        )

    raw = _resolve_input(text, file_obj)
    if len(raw) > settings.max_input_chars:
        raise gr.Error(
            f"Input is too long ({len(raw):,} characters; limit {settings.max_input_chars:,}). "
            "Please paste just the term sheet."
        )
    report = run_pipeline_sync(raw, run_critic=run_critic)
    md = to_markdown(report)

    # Always offer a markdown download; offer a PDF too if pdflatex is available.
    out_dir = Path(tempfile.mkdtemp())
    md_path = out_dir / "termsheet_report.md"
    md_path.write_text(md, encoding="utf-8")
    files = [str(md_path)]
    try:
        pdf_path = to_pdf(report, out_dir / "termsheet_report.pdf")
        files.append(str(pdf_path))
    except RuntimeError:
        pass  # no TeX installed — markdown only

    return md, report.model_dump(mode="json"), files


def build_ui() -> gr.Blocks:
    with gr.Blocks(title="Term-Sheet Risk Agent") as demo:
        gr.Markdown(
            "# 📑 Term-Sheet Risk Agent\n\n"
            "A **derivative term sheet** is the document that defines a structured financial product "
            "— its underlyings, payoff, barriers, coupons and dates. This agent reads one and, in a "
            "single pass:\n\n"
            "1. **Extracts** the key economics.\n"
            "2. **Classifies** the product and the **pricing model** a bank would need to value it.\n"
            "3. **Flags the _risks-not-in-model_** — the risks that pricing model does *not* capture "
            "(the core question a model-validation / risk team asks).\n"
            "4. **Critiques** its own assessment for gaps.\n\n"
            "Under the hood: an LLM agent pipeline (OpenAI Agents SDK + Claude) over a retrieval "
            "knowledge base of pricing-model assumptions and known risks.\n\n"
            "**To try it:** load a sample (or paste / upload your own) on the left, then click "
            "**Analyze** on the right. The first run takes ~30–60s while the model loads.\n\n"
            "_Demonstration on synthetic / public examples only — not investment, pricing, or "
            "model-validation advice._"
        )
        with gr.Row():
            with gr.Column(scale=1):
                sample = gr.Dropdown(
                    choices=_sample_choices(), label="Load a sample term sheet", value=None
                )
                text = gr.Textbox(label="…or paste term-sheet text", lines=14)
                file_obj = gr.File(label="…or upload (.txt / .pdf)", file_types=[".txt", ".pdf"])
            with gr.Column(scale=2):
                with gr.Row():
                    run_critic = gr.Checkbox(value=True, label="Run critic review", scale=1)
                    go = gr.Button("Analyze", variant="primary", scale=0)
                report_md = gr.Markdown(label="Report")
                with gr.Accordion("Structured output (JSON)", open=False):
                    report_json = gr.JSON()
                downloads = gr.File(label="Download report", file_count="multiple")

        sample.change(_load_sample, inputs=sample, outputs=text)
        go.click(
            analyze,
            inputs=[text, file_obj, run_critic],
            outputs=[report_md, report_json, downloads],
        )

    return demo


def main() -> None:
    build_ui().launch(auth=get_settings().gradio_auth())


if __name__ == "__main__":
    main()
