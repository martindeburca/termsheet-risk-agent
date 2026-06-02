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


def analyze(text: str, file_obj, run_critic: bool, provider: str, api_key: str):
    settings = get_settings()
    api_key = (api_key or "").strip()

    # Use the visitor's key if provided; otherwise fall back to the server's env key.
    if not api_key and not settings.has_api_key():
        raise gr.Error(
            "No API key available. Paste your own key above, or (for local use) set "
            "ANTHROPIC_API_KEY / OPENAI_API_KEY in .env."
        )

    raw = _resolve_input(text, file_obj)
    report = run_pipeline_sync(
        raw,
        run_critic=run_critic,
        provider=provider if api_key else None,
        api_key=api_key or None,
    )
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
            "# Term-Sheet Risk Agent\n"
            "Parse a structured-derivative term sheet, classify the product and the pricing "
            "model it requires, and flag **risks-not-in-model**. "
            "_Synthetic / public examples only — not investment or validation advice._"
        )
        with gr.Row():
            with gr.Column(scale=1):
                sample = gr.Dropdown(
                    choices=_sample_choices(), label="Load a sample term sheet", value=None
                )
                text = gr.Textbox(label="…or paste term-sheet text", lines=14)
                file_obj = gr.File(label="…or upload (.txt / .pdf)", file_types=[".txt", ".pdf"])
                run_critic = gr.Checkbox(value=True, label="Run critic review")
                with gr.Accordion("Use your own API key (optional)", open=False):
                    provider = gr.Radio(
                        choices=["anthropic", "openai"], value="anthropic", label="Provider"
                    )
                    api_key = gr.Textbox(
                        label="API key",
                        type="password",
                        placeholder="sk-… (used only for this request, never stored)",
                    )
                    gr.Markdown(
                        "_Leave blank to use the host's configured key. Keys you paste are used "
                        "for that single request and are not logged or persisted._"
                    )
                go = gr.Button("Analyze", variant="primary")
            with gr.Column(scale=2):
                report_md = gr.Markdown(label="Report")
                with gr.Accordion("Structured output (JSON)", open=False):
                    report_json = gr.JSON()
                downloads = gr.File(label="Download report", file_count="multiple")

        sample.change(_load_sample, inputs=sample, outputs=text)
        go.click(
            analyze,
            inputs=[text, file_obj, run_critic, provider, api_key],
            outputs=[report_md, report_json, downloads],
        )

    return demo


def main() -> None:
    build_ui().launch()


if __name__ == "__main__":
    main()
