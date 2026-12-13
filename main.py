"""Bitcoin Next Friday: one number, one reason.

Writes a single exact USD call for next Friday, with the one
concrete reason behind it, to /output/entry.txt.
"""

import os
from pathlib import Path

CALL_LINE = (
    "BTC $49,250 next Friday: the Dec 10 flush to $45,649 left shorts crowded "
    "into thin December liquidity; a week of covering reclaims the $50k "
    "breakdown shelf's underside and stalls at $49,250."
)
CHAR_CEILING = 199


def check_line(text):
    if not text.strip():
        raise ValueError("call line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("call must stay on one line")
    if len(text) > CHAR_CEILING:
        raise ValueError(f"call is {len(text)} chars, over the {CHAR_CEILING} ceiling")
    if "$49,250" not in text:
        raise ValueError("call lost its exact number")
    return text


def write_entry(text):
    shelf = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt")
    shelf.parent.mkdir(parents=True, exist_ok=True)
    shelf.write_text(text + "\n", encoding="utf-8")
    return shelf


def main():
    checked = check_line(CALL_LINE)
    write_entry(checked)
    print(checked)
    return checked


if __name__ == "__main__":
    main()
