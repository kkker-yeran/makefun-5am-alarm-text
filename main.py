#!/usr/bin/env python3
"""Write one short funny line: the text an alarm clock sends at 5 A.M."""

import argparse
import sys
from pathlib import Path
from typing import Final

ENTRY: Final = (
    "I didn't choose 5 A.M. You outsourced your ambition to a plastic "
    "box, and now I've come to collect."
)
DEFAULT_OUTPUT: Final = "/output/entry.txt"
MIN_LENGTH: Final = 1
MAX_LENGTH: Final = 140


def validate_entry(text: str) -> str:
    """Return text if it passes the competition gate, else raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    cleaned = text.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(cleaned) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(cleaned)}"
        )
    if not cleaned.endswith("."):
        raise ValueError("entry must end with a period")
    return cleaned


def write_entry(text: str, output_path: str) -> Path:
    """Validate text, write it as one line to output_path, and return the path."""
    validated = validate_entry(text)
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(validated + "\n", encoding="utf-8")
    return path


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the 5 A.M. alarm clock text to a file."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    try:
        write_entry(ENTRY, args.output)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(validate_entry(ENTRY))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
