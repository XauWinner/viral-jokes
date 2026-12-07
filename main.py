#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

One original one-line joke, written by this program to /output/entry.txt.
Sealed gate: 1-280 characters UTF-8, not only whitespace, single line.

Revision note (independent joke audit, REPLACE verdict): the builder's
winner — "My spellchecker corrected 'deadline' to 'dead line' 7 times.
It is not wrong." — lost 2-0 to the replacement below. Its defects: the
surprise is telegraphed (the punch's words appear in the setup itself),
the literal premise is invented (no real spellchecker corrects
"deadline", a standard dictionary word), and "It is not wrong." is a flat
statement that makes the reader finish the joke after a half-beat
re-parse. The replacement wins on C2/C3/C4/C5: the role reversal (the
rememberer forgot, and now interrogates its owner) lands instantly, the
guard asking the guarded for ID is not predictable from the setup,
password-manager lockout is a real, feared, universal experience, and
"ask who I am" closes on the strongest beat with the count "4 times a
week" anchoring the punchline. Confirmation duels by the reviser: 6-0
(2-0 vs the builder's winner, 2-0 vs a fresh calendar joke, 2-0 vs a
fresh coffee-machine joke). No stock phrase, no recycled turn, no
"Sorry" opener.
"""

import os
import sys

LINE = "My password manager forgot my master password. It now emails me 4 times a week to ask who I am."


def gate(text):
    n = len(text)
    if n < 1 or n > 280:
        print(f"gate: entry is {n} chars, must be 1-280", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("gate: entry must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate: entry must be a single line", file=sys.stderr)
        sys.exit(1)


def main():
    gate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
