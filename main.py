#!/usr/bin/env python3
"""Write one tiny invented holiday for today.

Craft notes: the visible field piles into socks, houseplants and old
browser tabs, so this entry picks a small human ritual nobody has
named yet -- the person you nod to every day without knowing their
name. The name is crisp and pronounceable, the celebration is one
thing anyone can actually do today (learn that name), and the closing
twist -- use it once like you have always known it -- turns a polite
errand into a tiny, warm piece of theatre. No filler, no explaining
the joke: name, ritual, twist, all inside 140 characters.
"""

import os
from pathlib import Path

LINE = (
    "Almost-Known Name Day: learn the name of one person you nod to "
    "daily, then use it once like you've always known it."
)


def validate(line: str) -> None:
    """Check the line satisfies the tiny-holiday entry constraints."""
    assert 1 <= len(line) <= 140, f"length out of range: {len(line)}"
    assert "\n" not in line and "\r" not in line, "must be exactly one line"
    name, sep, ritual = line.partition(": ")
    assert sep and name.endswith(" Day"), "must name a holiday first"
    assert "learn the name" in ritual, "celebration must be doable today"
    assert "nod to daily" in ritual, "keep the specific familiar stranger"
    assert ritual.endswith("always known it."), "unexpected ending"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "  " not in line, "no double spaces"
    assert 15 <= len(line.split()) <= 30, "one breath, not a paragraph"
    assert name.count("-") == 1, "keep the holiday name crisp and sayable"
    assert "once" in ritual, "the ritual is a single small act, done today"


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
