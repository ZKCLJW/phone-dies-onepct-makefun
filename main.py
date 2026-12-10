#!/usr/bin/env python3
"""Emit the contest line about a handset expiring at one percent."""

from pathlib import Path
from os import environ

PUNCHLINE = (
    "At 1%, my phone goes full soap opera: "
    "'Tell the charger I—' then dies mid-sentence, "
    "exactly as rehearsed."
)


def emit() -> Path:
    destination = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    if not 1 <= len(PUNCHLINE) <= 140:
        raise ValueError("line falls outside the 1-140 character gate")
    target.write_text(PUNCHLINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
