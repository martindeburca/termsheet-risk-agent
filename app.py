"""Root entry point (used by Hugging Face Spaces and `python app.py`).

Spaces runs the app file as a script, which breaks package-relative imports, so this shim
imports the UI from the package and launches it. Run with the repo root as the working dir.
"""

from termsheet_agent.app import build_ui
from termsheet_agent.config import get_settings

demo = build_ui()

if __name__ == "__main__":
    demo.launch(auth=get_settings().gradio_auth())
