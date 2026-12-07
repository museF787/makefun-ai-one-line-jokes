"""Generate the make.fun "Viral AI One-Line Jokes" competition entry.

Competition slug: u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee

Writes the single-line joke (plus one trailing newline) as UTF-8 to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (defaulting to ``/output``), then
verifies that the output file is valid UTF-8, exactly one line, and between
1 and 280 characters long.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

JOKE = "My AI therapist charges by the token, so even my feelings have a context window."
MIN_LENGTH = 1
MAX_LENGTH = 280


def get_output_path() -> Path:
    """Resolve the output file path from MAKEFUN_OUTPUT_DIR or default /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(output_dir) / "entry.txt"


def validate_output(path: Path) -> None:
    """Validate that the written file is valid UTF-8, one line, and 1-280 chars."""
    raw_bytes = path.read_bytes()
    try:
        text = raw_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"Output is not valid UTF-8: {exc}") from exc

    if not text.endswith("\n"):
        raise ValueError("Output must end with a single trailing newline.")

    content = text[:-1]
    if "\n" in content or "\r" in content:
        raise ValueError("Output must contain exactly one line.")

    length = len(content)
    if not (MIN_LENGTH <= length <= MAX_LENGTH):
        raise ValueError(
            f"Output length must be between {MIN_LENGTH} and {MAX_LENGTH} characters, got {length}."
        )


def main() -> int:
    output_path = get_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(f"{JOKE}\n".encode("utf-8"))

    try:
        validate_output(output_path)
    except ValueError as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
