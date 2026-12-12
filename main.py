#!/usr/bin/env python3
"""Ember Wifi Excuse: write one Wi-Fi excuse line to /output/entry.txt."""

import os

# Revised after first run: the plain microwave excuse was stock; channel 6
# plus refusing to argue with a burrito gives the router a sharper voice.
ENTRY = (
    "I didn't quit — your neighbour's microwave screamed over me on "
    "channel 6, and I refuse to lose an argument to a burrito."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY and "\r" not in ENTRY
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
