import subprocess
import sys
from pathlib import Path

ENTRY = Path("/output/entry.txt")
EXPECTED = (
    "I'm 99% full, so delete those 4,000 blurry photos or I start "
    "posting your camera roll to the family group chat."
)


def test_gate():
    subprocess.run([sys.executable, "main.py"], check=True)
    raw = ENTRY.read_bytes()
    text = raw.decode("utf-8")
    assert text == EXPECTED + "\n"
    assert text.count("\n") == 1
    assert "\r" not in text
    assert 1 <= len(text.strip()) <= 200
    assert text.strip()
    assert len(text.strip()) == len(EXPECTED)
    assert len(raw) == len(EXPECTED.encode("utf-8")) + 1
