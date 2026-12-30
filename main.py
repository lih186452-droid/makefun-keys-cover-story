import re
from pathlib import Path

ENTRY = "We locked the latch ourselves because your parents are inside meeting the girlfriend you called a coworker, and we charge extra for cover stories."
OUTPUT = Path("/output/entry.txt")


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("Expected 1 to 200 characters")
    if ENTRY.splitlines() != [ENTRY] or not re.fullmatch(r"[^.!?]+[.!?]", ENTRY):
        raise ValueError("Expected one single-line sentence")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
