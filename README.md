[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Vins1206/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Vins1206/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

A make.fun entry: a small pure-stdlib Python program that writes tomorrow's
BTC call — one committed thesis in two sentences — to `/output/entry.txt`.

## The call

> Tomorrow, Dec 9, BTC falls to $45,800 as sellers defend the $48,653 rejection and momentum fades below $47,000. The call is dead if BTC closes an hour above $48,653.

Direction: down to **$45,800**. Catalyst: sellers defending the **$48,653**
rejection. Invalidation: an hourly close above **$48,653** — the mirror of
the thesis, so the call is checkable and dead on its own terms.

## Anchor (live price at build time)

2026-12-08 00:31 UTC / 07:31 WIB — BTC **$47,151** (CoinGecko, +1.46% 24h),
$47,141 (Coinbase spot); 24h low $45,875, 24h high $48,653. The program runs
offline in the grading sandbox, so the call is fixed at build time from that
live anchor rather than fetched at runtime.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no arguments. `main.py` asserts the call is
1–400 characters and exactly two sentences, then writes it to
`/output/entry.txt`.

## Competition

[BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) on make.fun — $2 prize pool, top 3 paid. Deadline 2026-12-09 07:00 WIB.
