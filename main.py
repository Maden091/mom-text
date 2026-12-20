"""Entry for make.fun: Mom Just Learned to Text: The One-Liner."""

from __future__ import annotations

import os
import re
from pathlib import Path

ONE_LINER = 'Mom signs every grocery text "Regards, Brenda," even the urgent one shouting "HAM."'

MAX_CHARS = 140
MIN_WORDS = 12
MAX_WORDS = 14
URL_PATTERN = re.compile(
    r"(https?://|www\.|\b[a-z0-9-]+\.(com|net|org|io|fun|co|ly|me)(/\S*)?\b)",
    re.IGNORECASE,
)
CONTROL_CHAR_PATTERN = re.compile(r"[\x00-\x1f\x7f]")


def validate_line(text: str) -> str:
    """Validate that the output is a single clean 12-14 word line within 140 chars."""
    if not text:
        raise ValueError("Line must not be empty.")
    if text != text.strip():
        raise ValueError("Line must not have leading or trailing whitespace.")
    if CONTROL_CHAR_PATTERN.search(text):
        raise ValueError("Line must be a single line without control characters.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Line exceeds {MAX_CHARS} characters ({len(text)}).")
    if URL_PATTERN.search(text):
        raise ValueError("Line must not contain a URL.")
    words = text.split()
    if not (MIN_WORDS <= len(words) <= MAX_WORDS):
        raise ValueError(
            f"Line must be between {MIN_WORDS} and {MAX_WORDS} words (got {len(words)})."
        )
    return text


def output_directory() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when set, otherwise default to /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(env_dir) if env_dir else Path("/output")


def main() -> None:
    line = validate_line(ONE_LINER)
    out_dir = output_directory()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
