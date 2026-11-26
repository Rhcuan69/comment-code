"""Write the entry for make.fun's "The Comment Above the Code" bounty.

Pure Python stdlib only. The program writes a single line -- a comment a
developer might leave above fragile production code -- to
$OUTPUT_DIR/entry.txt (default /output/entry.txt). Deterministic: the same
text is written on every run.

The line is validated against the competition gate before it is written:
UTF-8 text, a single line, 1 to 200 characters, not only white space.
"""

import os
import sys
from pathlib import Path

ENTRY = "// do not delete this comment. production reads it somehow. i stopped asking how."


def validate(text: str) -> None:
    """Mirror the competition gate: fail loudly instead of writing bad output."""
    if not text or text != text.strip():
        sys.exit("entry must be non-empty and not padded with whitespace")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    if not 1 <= len(text) <= 200:
        sys.exit("entry must be 1 to 200 characters, got %d" % len(text))
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_dir.joinpath("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
