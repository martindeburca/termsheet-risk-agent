"""Load a term sheet from disk (PDF or text) into raw text."""

from __future__ import annotations

from pathlib import Path


def load_termsheet(path: str | Path) -> str:
    """Return the text content of a term sheet at ``path``.

    ``.pdf`` is parsed with pypdf; everything else is read as UTF-8 text.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(path)

    if path.suffix.lower() == ".pdf":
        return _read_pdf(path)
    return path.read_text(encoding="utf-8")


def _read_pdf(path: Path) -> str:
    from pypdf import PdfReader

    reader = PdfReader(str(path))
    pages = [page.extract_text() or "" for page in reader.pages]
    text = "\n\n".join(pages).strip()
    if not text:
        raise ValueError(
            f"No extractable text in {path} — it may be a scanned image (OCR not supported)."
        )
    return text
