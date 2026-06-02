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

# Deploying to Hugging Face Spaces

Hugging Face Spaces reads the configuration from the **front-matter of the repo-root
`README.md`**. To deploy:

1. Create a new **Gradio** Space.
2. Copy the YAML front-matter block above into the top of the Space's root `README.md`
   (or merge it into this repo's root `README.md` if the repo *is* the Space).
3. Add `spaces/requirements.txt` as the Space's root `requirements.txt` (Spaces installs from it).
4. In **Settings → Variables and secrets**, add:
   - `ANTHROPIC_API_KEY` (secret) — and optionally `ANTHROPIC_MODEL`.
   - or set `LLM_PROVIDER=openai` and `OPENAI_API_KEY`.
5. The entry point is the repo-root `app.py` shim, which launches the Gradio UI.

The bundled synthetic samples let visitors try the app immediately; a valid API key is
required for the analysis to run.
