#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note - entry for https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98 by @piratedyan-02.
Writes one fixed deterministic line to /output/entry.txt.
"""
import os
from pathlib import Path

LINE = 'Dear hero who left two drops: your generosity is noted, your refill is pending, and the machine has started a support group in your honor.'

def main():
    assert "\n" not in LINE and len(LINE) <= 180
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
