#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes one line to /output/entry.txt: a single exact Bitcoin USD
price for next Friday (Dec 18) and the one positioning reason behind
it. Deterministic, stdlib only, no network, no input.
"""

import os

# SPDX-License-Identifier: MIT

ENTRY = (
    # One number, one reason: after the failed $49,000 reclaim, the
    # longs trapped above it need an exit, so they supply every
    # bounce and the Friday print stays below that level.
    "Bitcoin $48,310 next Friday, Dec 18: trapped longs from the "
    "failed $49,000 reclaim will treat rallies as exit liquidity."
)


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert "\n" not in line, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
