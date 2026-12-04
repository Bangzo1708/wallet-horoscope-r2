#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry (round 2).

Writes one horoscope line for a crypto wallet, for next week, to
/output/entry.txt. Fully deterministic: the same text every run.

Chosen line (after comparing 3 candidates):
  "The stars say your airdrop arrives Tuesday. The gas fee says it was never yours."
Why this one:
  1. Theme fit: reads as a horoscope ("The stars say..."), names next
     week (Tuesday), and is specific to wallet life (airdrop, gas fee).
  2. Originality: subverts the astrology setup by making the gas fee the
     real oracle; no stock astrology ("Mercury retrograde") and no stock
     trading slang ("to the moon", "HODL", "diamond hands").
  3. Punchline: two parallel sentences, the second flips the first —
     the airdrop you waited for was never really yours once gas is paid.
     Short, repeatable, and painfully true of a real wallet week.

Rejected candidates:
  A. "Next week, your dust becomes a fortune — in the coin you
     panic-sold three years ago." (one-layer twist, weaker punchline)
  C. "Next week you will sell the dip, buy the top, and call it a
     strategy." (funny, but "sell the dip / buy the top" is tired slang)
"""

import os

ENTRY = "The stars say your airdrop arrives Tuesday. The gas fee says it was never yours."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    words = text.split()
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"entry must be 1-140 chars, got {len(text)}")
    if len(words) > 20:
        raise SystemExit(f"entry must be at most 20 words, got {len(words)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Read back and confirm exactly what was written: one line, same text.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n":
        raise SystemExit("written entry does not match expected text")
    if written.count("\n") != 1:
        raise SystemExit("entry file must contain exactly one line")


if __name__ == "__main__":
    main()
