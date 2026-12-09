#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes a single sharp ETH price call for tomorrow to /output/entry.txt.
Standard library only. Deterministic: two runs produce byte-identical output.
"""

import os

ENTRY = (
    "ETH falls tomorrow: Bitcoin losing $47,000 drags ETH down with it "
    "as extreme fear grips the market. "
    "Call is wrong if ETH trades above $1,468."
)


def main():
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
