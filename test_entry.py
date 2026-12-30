import re
import subprocess
import sys
from pathlib import Path

EXPECTED = "We locked the latch ourselves because your parents are inside meeting the girlfriend you called a coworker, and we charge extra for cover stories."


def test_entry():
    subprocess.run([sys.executable, Path(__file__).with_name("main.py")], check=True)
    data = Path("/output/entry.txt").read_bytes()
    assert data == EXPECTED.encode("utf-8")
    entry = data.decode("utf-8")
    assert entry.splitlines() == [entry]
    assert 1 <= len(entry) <= 200
    assert re.fullmatch(r"[^.!?]+[.!?]", entry)
    print("OK")


if __name__ == "__main__":
    test_entry()
