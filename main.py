#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (one committed thesis, two sentences) to
/output/entry.txt. Pure stdlib, no network: the call was fixed at build
time from the live anchor price.

Anchor (2026-12-08 00:31 UTC / 07:31 WIB): BTC $47,151 (CoinGecko,
+1.46% 24h), $47,141 (Coinbase spot); 24h low $45,875, 24h high $48,653.
Thesis: the $48,653 high rejected, price already $1,500 below it, so
tomorrow is a fade of that rejection back toward the $45,800 area.
Invalidation is the mirror of the thesis: an hourly close above the
rejected high kills the call.
"""

from pathlib import Path

CALL = (
    "Tomorrow, Dec 9, BTC falls to $45,800 as sellers defend the $48,653 "
    "rejection and momentum fades below $47,000. "
    "The call is dead if BTC closes an hour above $48,653."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-400 UTF-8 chars,
    # and the judge wants exactly one or two sentences.
    assert 1 <= len(CALL) <= 400, f"call is {len(CALL)} chars, must be 1-400"
    assert CALL.count(".") == 2, "call must be exactly two sentences"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(CALL + "\n", encoding="utf-8")
    print(CALL)


if __name__ == "__main__":
    main()
