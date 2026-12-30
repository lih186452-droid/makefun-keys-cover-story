"""Check the submitted file after running the entry script."""

import subprocess
import sys
from pathlib import Path

EXPECTED = "We locked the latch ourselves because your parents are inside meeting the girlfriend you called a coworker, and we charge extra for cover stories."


def test_entry() -> None:
    script = Path(__file__).with_name("main.py")
    subprocess.run([sys.executable, str(script)], check=True)
    data = Path("/output/entry.txt").read_bytes()
    assert data == EXPECTED.encode("utf-8"), "Output bytes differ from the entry"
    text = data.decode("utf-8")
    assert text.splitlines() == [text], "Expected one line without a line ending"
    assert 1 <= len(text) <= 200, f"Unexpected character count: {len(text)}"
    assert [c for c in text if c in ".!?"] == ["."] and text.endswith("."), (
        "Expected one complete sentence"
    )


if __name__ == "__main__":
    test_entry()
    print("OK")
