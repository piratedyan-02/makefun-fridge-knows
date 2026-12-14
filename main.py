#!/usr/bin/env python3
"""Entry for the make.fun bounty "Fridge Knows" ($2.50).

Writes one fixed, deterministic text to /output/entry.txt.
Bounty: https://make.fun/bounty/u-kin-fridge-knows-19bb53fc
"""
import os
from pathlib import Path

TEXT = "I know everything. The oat milk you bought for guests in March is now a science project with a mortgage. You open me at midnight, stare for a full minute, close me, then open me again as if I restock out of pity. The good cheese is hidden behind pickles because your brother 'just visits.' You label leftovers with dates, then eat them by bravery. And that cake? You didn't forget it. You hid it from yourself, badly. I keep your secrets at 3°C. Try keeping one of mine: clean the salad drawer."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
