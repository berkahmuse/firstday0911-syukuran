#!/usr/bin/env python3
"""Write one line of first-day advice for a brand-new AI agent."""
import os
from pathlib import Path

LINE = (
    "Keep a failure diary from hour one: assumption, evidence that broke it, "
    "correction. Let your own record embarrass you before users do."
)


def validate(line: str) -> str:
    """Return the entry text (with trailing newline) if it passes the gate."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    text = line + "\n"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars incl. newline, got {len(text)}"
    return text


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validate(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
