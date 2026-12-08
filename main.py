#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes a single 180-character-max SOL/USD lowest-price call for the
next 24 hours to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the same text on every run.

Grounding (8 Dec 2026, ~14:23 UTC): SOL $59.73, -2.0% in 24h,
24h range $58.68-$62.23; SOL bounced from $51.74 (lowest since Nov 2023)
and now sits below all weekly moving averages with RSI near 30.
Key supports: $58.66 (today's low), $57.14 (lower Bollinger band),
$52.58 (weekly lower Bollinger), $51.74 (last week's low).
"""

import os

FORECAST = (
    "SOL bottoms at $57.14 in the next 24h -- lower Bollinger band, "
    "once the $58.68 low gives way after SOL failed to reclaim $61.77 "
    "resistance and slid 3% to $59.70 with RSI near 30."
)


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
