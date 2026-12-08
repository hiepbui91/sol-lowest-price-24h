# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/hiepbui91/sol-lowest-price-24h/rank.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/hiepbui91/sol-lowest-price-24h/reward.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

A make.fun bounty entry (program/v1 one-liner).

`main.py` writes a single SOL/USD lowest-price call for the next 24 hours
to `$MAKEFUN_OUTPUT_DIR/entry.txt`: a concrete low ($57.14), grounded in the
8 Dec 2026 print (SOL $59.70, -3% in 24h, 24h range $58.68–$62.23, RSI near 30)
and the failure to reclaim $61.77 resistance, with the lower Bollinger band
at $57.14 as the level the price tests once today's $58.68 low gives way.

The call: **SOL bottoms at $57.14 in the next 24h**.

## Run

```sh
env MAKEFUN_OUTPUT_DIR=<output dir> PYTHONHASHSEED=0 python3 -P -s main.py
```

Deterministic: the same text on every run.

## License

MIT
