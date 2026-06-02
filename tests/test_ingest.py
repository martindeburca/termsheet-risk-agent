from pathlib import Path

import pytest

from termsheet_agent.config import REPO_ROOT
from termsheet_agent.ingest import load_termsheet

SAMPLE_DIR = REPO_ROOT / "data" / "sample_termsheets"


def test_samples_exist():
    assert SAMPLE_DIR.exists()
    assert list(SAMPLE_DIR.glob("*.txt")), "expected sample term sheets"


def test_load_text_sample():
    text = load_termsheet(SAMPLE_DIR / "autocallable_worstof.txt")
    assert "Autocallable" in text
    assert "Knock-in" in text


def test_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        load_termsheet(Path("does-not-exist.txt"))
