import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from series_text import MAX_CHARS, SERIES_SO_FAR, entry_text


def test_text_passes_gate():
    text = entry_text()
    assert 1 <= len(text) <= MAX_CHARS
    assert text == SERIES_SO_FAR
    assert text.strip()
    assert text.encode("utf-8").decode("utf-8") == text


def test_series_shape():
    text = entry_text()
    assert text.startswith('"The Last Ferry Notice"')
    assert "1 EMBER." in text
    assert "Next? A:" in text and "B:" in text
    assert "The Viewer:" in text


def test_main_writes_entry(tmp_path):
    out = tmp_path / "out"
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(out))
    p = subprocess.run([sys.executable, "-P", "-s", os.path.join(ROOT, "main.py")],
                       env=env, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    written = (out / "entry.txt").read_text(encoding="utf-8")
    assert written == SERIES_SO_FAR
    assert 1 <= len(written) <= MAX_CHARS
