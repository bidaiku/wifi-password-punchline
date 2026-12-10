"""Wi-Fi Password Punchline Sprint entry.

Prints one tight line of comedy about a guest Wi-Fi password that
nobody wants to reset, and writes the same line to /output/entry.txt
when that directory is available.
"""

from pathlib import Path

ENTRY_LINE = (
    "Nobody wants to reset the Wi-Fi password, so 'Guest123' has "
    "outlived three routers, two roommates, and one relationship."
)

MAX_LINE_LENGTH = 140
OUTPUT_PATH = Path("/output/entry.txt")


def normalize_line(line: str) -> str:
    """Collapse stray whitespace so the punchline stays one clean line."""
    return " ".join(line.split())


def validate_line(line: str) -> bool:
    """Check the line fits the sprint rules: one line, on-topic, <=140 chars."""
    if not line:
        return False
    if len(line) > MAX_LINE_LENGTH:
        return False
    if "\n" in line:
        return False
    return "Wi-Fi password" in line


def write_entry(line: str) -> None:
    """Best-effort write to the output file; printing is the fallback."""
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    except OSError:
        # A read-only or missing /output should never sink the joke.
        pass


def main() -> None:
    line = normalize_line(ENTRY_LINE)
    assert validate_line(line), "entry line must be a valid one-liner"
    assert len(line) <= MAX_LINE_LENGTH, "entry line exceeds 140 characters"
    assert line.count("Guest123") == 1, "guest password should land once"
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
