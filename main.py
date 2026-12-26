#!/usr/bin/env python3
"""Write a one-line excuse from a phone battery dying at 12 percent."""

import os
import sys

# Twelve percent is not a deathbed; it is the final notice after the
# warnings at twenty and the dimming at fifteen went ignored. What is
# left gets rationed for essentials, not spent on flashlight heroics.
ENTRY = (
    "I'm not dying at 12% — this is my two-weeks' notice. I warned you "
    "at 20, dimmed at 15, and now I'm rationing what's left for one "
    "Maps reroute, not your flashlight-and-hotspot era."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass
    sys.exit(0)


if __name__ == "__main__":
    main()
