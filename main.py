#!/usr/bin/env python3
"""Write one original office one-liner to the entry file."""

import os
from pathlib import Path

# The joke turns on a double meaning the setup earns: food left alone
# in a shared fridge, and a plan nobody in the office ever acts on.
JOKE = (
    "Dave labelled his yogurt in the office fridge 'Q3 strategy,' "
    "and three months later it's still the only plan in this building "
    "nobody has touched."
)


def main() -> None:
    # The gate accepts 1 to 280 characters of UTF-8 text.
    assert 1 <= len(JOKE) <= 280
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
