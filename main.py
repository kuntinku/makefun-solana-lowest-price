#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours — make.fun entry.

Writes one line to /output/entry.txt: a single predicted lowest SOL
price in USD for the next 24 hours, plus a few words of reasoning.

Price basis (checked 2026-12-08 ~15:00 UTC, public sources, no price
invented — Kraken public API + CoinGecko public API):
- SOL $59.20 now (Kraken last $59.20, CoinGecko $59.22, -2.42% 24h).
- The Dec 4-5 crash: $72 -> $52.99 low (Dec 5), $53.00 (Dec 4).
- Bounce fading with lower highs three days running: Dec 6 high
  $62.96, Dec 7 high $62.94, Dec 8 high $60.64; Dec 8 low $58.63,
  Dec 7 low $58.91, hourly lows descending through the day.
- Thesis: the post-crash bounce is spent, price pinned under $60,
  and the next leg breaks the Dec 6 low of $56.43, flushing toward
  the $53.00 crash shelf. The call is $55.76 — a break of the Dec 6
  low, confirmed by an hourly close under today's low of $58.63,
  stopping short of the crash shelf.
- Revision: the first draft said only "sellers break the low"; the
  trigger is now explicit (an hourly close under $58.63), so the
  call is one a trader can act on rather than a bare direction.
"""

import os

ENTRY = (
    "Lowest SOL $55.76: the bounce is spent, lower highs $62.96, "
    "$62.94, $60.64, and an hourly close under $58.63 breaks the "
    "Dec 6 low of $56.43 toward the $53.00 crash shelf."
)

# The competition gates entry.txt at 1-180 characters (line + newline).
# Enforced here so an over-long entry fails loudly at build time,
# not silently on the server.
MAX_CHARS = 180


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
