#!/usr/bin/env python3
"""Write the single entry line to /output/entry.txt (deterministic)."""

import os

ENTRY = "Hey, don't short at 5.66 the coin that already pumped 147% today — it wicks to 8.75 between your 2-minute alerts and liquidates your $15 while you're still typing 'just one more dip'."


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
