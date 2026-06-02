---
title: Term-Sheet Risk Agent
emoji: 📑
colorFrom: green
colorTo: blue
sdk: gradio
sdk_version: 6.15.2
app_file: app.py
pinned: false
---

# Term-Sheet Risk Agent

Parse a structured-derivative **term sheet**, classify the product and the **pricing model it
requires**, retrieve the relevant model considerations from a knowledge base, and flag
**risks-not-in-model** — in a Gradio UI, exportable as a PDF.

> A public capability showcase. All bundled examples and knowledge are **synthetic or
> textbook-level public** content. Not investment, pricing, or model-validation advice.

## What it does

An agent pipeline (OpenAI Agents SDK, Claude by default via the LiteLLM adapter):

1. **Extractor** — raw term-sheet text → structured `TermSheet` (underlyings, barriers, autocall, coupons…).
2. **Classifier** — `TermSheet` → product family + the pricing model it requires (Black–Scholes,
   local vol, stochastic/local-stochastic vol, LGM/Hull–White, multi-factor rates, multi-asset…).
3. **Risk assessor** — searches a markdown **knowledge base** (RAG over Chroma) for the chosen
   model's assumptions, calibration instruments and known risks, then emits a `RiskAssessment`
   whose findings cite their source.
4. **Critic** — reviews the assessment for unsupported claims and missing standard risks.

The structured outputs are rendered to markdown and (where `pdflatex` is available) PDF.

## Quick start

```bash
# 1. Install (uses uv; see https://docs.astral.sh/uv/)
uv sync

# 2. Configure a provider
cp .env.example .env
#   edit .env: set ANTHROPIC_API_KEY (default provider) — or LLM_PROVIDER=openai + OPENAI_API_KEY

# 3. Run the UI
uv run python app.py            # open the printed local URL, pick a sample, Analyze
```

## Evaluate / test

```bash
uv run pytest                      # schema/ingest/rag/report tests; pipeline test skips without a key
uv run python tests/eval/run_eval.py   # model accuracy, product accuracy, risk recall on the golden set
```

## Layout

```
termsheet_agent/      pipeline package (config, llm, schemas, ingest, extract, classify, rag, agents, report, app)
termsheet_agent/knowledge/   markdown knowledge base (one note per pricing model + product features)
data/sample_termsheets/      synthetic term sheets (also the eval golden set)
tests/                       unit tests + tests/eval (golden.jsonl, run_eval.py)
docs/termsheet-agent-plan.md build plan / spec
spaces/                      Hugging Face Spaces deployment files
```

## Configuration

All via environment / `.env` (see `.env.example`): `LLM_PROVIDER` (`anthropic` | `openai`),
`ANTHROPIC_MODEL` / `OPENAI_MODEL`, `EMBEDDING_MODEL`, `CHROMA_DIR`, `RAG_TOP_K`. When deployed
to a Space, the key is supplied as a Space **secret** (`ANTHROPIC_API_KEY`), read from the
environment exactly like a local `.env`.

**Public-deployment guardrails:** set `APP_PASSWORD` (a Space secret) to require a login on the app
(`APP_USERNAME` defaults to `guest`); leave it unset for an open / private Space. `MAX_INPUT_CHARS`
(default 20000) caps the term-sheet size accepted per request. Pair these with an Anthropic
**Workspace spend limit** on the key for a cost-capped public deployment.

## Deploy

See [`spaces/README.md`](spaces/README.md) for Hugging Face Spaces deployment.
