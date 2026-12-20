#!/usr/bin/env python3
"""One Packet, One Genius Upgrade (cap 180 characters, one sentence).

Gemini (gemini-4-neon) suggested peanut butter, soy and a soft egg
on 2026-12-20. I rewrote by hand, swapping soy for chilli crisp so
the bowl reads glossy and spicy, and kept the jammy egg as the
restaurant tell. One sentence, practical for a home cook.
Hand-written 2026-12-20.
"""
import os
from pathlib import Path

# Peanut butter for body, chilli crisp for heat, egg for luxury.
# Revised once by hand: 'glossy' sells the sauce in one word.
LINE = ("Fold in a spoon of peanut butter, chilli crisp and a "
        "jammy egg, and the packet turns into a glossy, spicy, "
        "restaurant-worthy bowl.")


def check_line(line):
    assert "\n" not in line
    assert len(line) <= 180, len(line)
    assert line.count(".") == 1
    assert "jammy egg" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
