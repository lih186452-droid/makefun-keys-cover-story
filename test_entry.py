"""Check the entry produced by the command-line script."""

import re
import subprocess
import sys
from pathlib import Path

EXPECTED = "We locked the latch ourselves because your parents are inside meeting the girlfriend you called a coworker, and we charge extra for cover stories."


def check_output(path: Path) -> None:
    data = path.read_bytes()
    assert data == EXPECTED.encode("utf-8"), "Unexpected output bytes"
    text = data.decode("utf-8")
    assert text.splitlines() == [text], "Expected one line"
    assert 1 <= len(text) <= 200, "Length outside bounty limits"
    assert re.fullmatch(r"[^.!?]+\.", text), "Expected one sentence"


def test_entry() -> None:
    subprocess.run([sys.executable, Path(__file__).with_name("main.py")], check=True)
    check_output(Path("/output/entry.txt"))


if __name__ == "__main__":
    test_entry()
    print("OK")
