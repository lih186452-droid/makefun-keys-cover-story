"""Write the keys' confession to the make.fun entry file."""

from pathlib import Path

ENTRY = (
    "We locked the latch ourselves because your parents are inside meeting the "
    "girlfriend you called a coworker, and we charge extra for cover stories."
)
OUTPUT = Path("/output/entry.txt")


def check_length(text: str) -> None:
    size = len(text)
    if not 1 <= size <= 200:
        raise ValueError(f"Entry must contain 1 to 200 characters, got {size}.")


def check_line(text: str) -> None:
    if text.splitlines() != [text]:
        raise ValueError("Remove all line breaks, including any final newline.")


def check_sentence(text: str) -> None:
    if not text.endswith("."):
        raise ValueError("The entry must end with a period.")
    for position, character in enumerate(text[:-1], start=1):
        if character in ".!?":
            raise ValueError(
                f"Unexpected sentence ending {character!r} at character {position}."
            )


def main() -> None:
    check_length(ENTRY)
    check_line(ENTRY)
    check_sentence(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
