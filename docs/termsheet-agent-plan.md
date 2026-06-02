# Term-Sheet Risk Agent — Build Plan

A public capability showcase: parse a structured-derivative **term sheet**, classify the product,
identify the pricing model it requires, retrieve the relevant validation considerations, and flag
**risks-not-in-model** — rendered in a Gradio UI and exportable as a PDF.

> This is the public sibling of a separate, private model-validation project. Everything here uses
> **synthetic or textbook-level public** content only — no proprietary data or client material.

## Goal
Input: a (synthetic / public) structured-derivative term sheet (PDF or text).
Output: extracted economics, product classification, required pricing model, and a structured
risks-not-in-model report — in a Gradio UI, exportable as PDF.

## Locked decisions
- **LLM provider:** Claude (Anthropic) as default, behind a thin configurable provider layer (OpenAI swappable).
- **Orchestration:** OpenAI Agents SDK, running Claude via its LiteLLM model adapter.
- **Showcase target:** Hugging Face Spaces (Gradio).

## Repo structure
```
LLM_Application/
├── README.md                      # public; describes the term-sheet agent only
├── pyproject.toml                 # uv-managed; Python 3.12
├── .env.example                   # ANTHROPIC_API_KEY=, OPENAI_API_KEY=, LLM_PROVIDER=anthropic
├── .gitignore
├── docs/
│   └── termsheet-agent-plan.md    # this document
├── termsheet_agent/
│   ├── __init__.py
│   ├── config.py                  # provider selection (Claude default), model names, settings
│   ├── llm.py                     # thin provider layer; returns an Agents-SDK Model (LiteLLM for Claude)
│   ├── schemas.py                 # Pydantic v2: TermSheet, ProductClassification, RiskFinding, RiskAssessment
│   ├── ingest.py                  # PDF/text -> raw text (pypdf); chunking helpers
│   ├── extract.py                 # raw text -> TermSheet (structured output via Agents SDK)
│   ├── classify.py                # TermSheet -> ProductClassification (product type + required model)
│   ├── knowledge/                 # markdown KB: per-model assumptions, calibration instruments, RNIM
│   │   ├── local_vol.md
│   │   ├── stochastic_vol_heston.md
│   │   ├── lgm_hull_white.md
│   │   └── ...
│   ├── rag.py                     # build/query Chroma store over knowledge/ (sentence-transformers)
│   ├── agents.py                  # OpenAI Agents SDK: Extractor -> Classifier -> Risk -> Critic
│   ├── report.py                  # RiskAssessment -> markdown -> PDF (LaTeX pipeline)
│   └── app.py                     # Gradio Blocks UI (HF Spaces entrypoint)
├── data/
│   └── sample_termsheets/         # synthetic term sheets (autocallable, KO barrier, range accrual, CMS, TARN)
├── tests/
│   ├── test_extract.py
│   ├── test_classify.py
│   └── eval/                      # golden set: term sheet -> expected product + expected key risks
│       ├── golden.jsonl
│       └── run_eval.py            # extraction accuracy + risk-coverage recall
└── spaces/
    └── README.md                  # HF Spaces front-matter (app_file, sdk: gradio, requirements)
```

## Pipeline (OpenAI Agents SDK, Claude via LiteLLM)
1. **Extractor agent** — raw term-sheet text -> `TermSheet` (notional, currency, underlying(s),
   payoff / structure, barriers, observation / coupon dates, autocall triggers, etc.) via structured output.
2. **Classifier agent** — `TermSheet` -> `ProductClassification`: product family (autocallable note,
   knock-out / knock-in barrier option, range accrual, CMS spread note, TARN, …) + required pricing
   model (Black-Scholes, local vol, Heston / stochastic vol, LGM / Hull-White, multi-factor, …) with rationale.
3. **Risk agent** — RAG-retrieves model considerations from `knowledge/` for the classified model, then
   emits `RiskAssessment`: model assumptions, calibration instruments, and a ranked list of
   **risks-not-in-model** (vol-of-vol, correlation / skew, gap / jump risk, wrong-way risk, basis,
   discretisation / American-feature error, …) + suggested stress scenarios. Each `RiskFinding` cites the
   KB snippet it came from.
4. **Critic agent** — reviews the assessment for unsupported claims, missing standard risks for that
   product, and citation integrity; returns pass / flagged notes.

## Knowledge base
Author 5–8 short markdown notes (one per pricing model) from public / textbook-level sources covering:
key assumptions, what is calibrated to what, and the standard risks-not-in-model. This is the RAG corpus
(Chroma + a sentence-transformers embedding model, e.g. `all-MiniLM-L6-v2`). No proprietary content.

## Sample data
Generate ~5 synthetic term sheets (plain text + a couple as PDFs) for the product families above, each
with a known correct classification and a known set of key risks — these double as the eval golden set.

## Tech / dependencies
Python 3.12 (uv). `openai-agents`, `litellm` (Claude adapter), `anthropic`, `openai`, `pydantic>=2`,
`chromadb`, `sentence-transformers`, `pypdf`, `gradio`. PDF report via the existing LaTeX pipeline
(`pdflatex`); fallback `weasyprint` if LaTeX is unavailable on Spaces.

## MVP vs stretch
- **MVP:** ingest text / PDF -> Extractor -> Classifier -> RAG Risk agent for 3–4 product families ->
  Gradio UI (extracted fields + classification + risk report) -> markdown / PDF export. Deploy to HF
  Spaces with bundled sample term sheets (offer a no-key demo / sample mode).
- **Stretch:** add the Critic agent; add a sanity-pricing tool (closed-form / MC vanilla price) via
  function calling; expand product coverage; run `tests/eval` and put the score in the README.

## Verification (end-to-end)
1. `uv run python -m termsheet_agent.app` -> open Gradio locally; upload each sample term sheet; confirm
   extraction fields, product + model classification, and a populated risks-not-in-model report render,
   and the PDF export opens and is **visually** correct (inspect the PDF, not just the exit code).
2. `uv run pytest` -> `test_extract.py` / `test_classify.py` pass on the synthetic set.
3. `uv run python tests/eval/run_eval.py` -> prints extraction accuracy and risk-coverage recall vs `golden.jsonl`.
4. Set `LLM_PROVIDER=openai` and re-run one sample to confirm the configurable provider layer works.
5. Push to HF Spaces; confirm the public link loads and a bundled sample produces a report.

## Out of scope / guardrails
- No real client term sheets or proprietary validation IP — those belong to the separate private project.
- `README.md`, Spaces config, and all public code describe **only** the term-sheet agent.
