"""Write the keys' confession as a single UTF-8 sentence."""

from pathlib import Path

ENTRY = "We locked the latch ourselves because your parents are inside meeting the girlfriend you called a coworker, and we charge extra for cover stories."
OUTPUT = Path("/output/entry.txt")


def check_length(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError("Entry must contain 1 to 200 characters.")


def check_line(text: str) -> None:
    if text.splitlines() != [text] or text != text.strip():
        raise ValueError("Entry must occupy one line without surrounding whitespace.")


def check_sentence(text: str) -> None:
    body = text[:-1]
    if not body or not text.endswith(".") or any(mark in body for mark in ".!?"):
        raise ValueError("Entry must be one sentence ending in a period.")


def validate(text: str) -> None:
    check_length(text)
    check_line(text)
    check_sentence(text)


def main(destination: Path = OUTPUT) -> None:
    validate(ENTRY)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
