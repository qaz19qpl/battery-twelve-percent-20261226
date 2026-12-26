#!/usr/bin/env python3
"""Write a one-line excuse from a phone battery dying at 12 percent."""

import os
import sys

# The battery is not failing; it is staging a tiny workplace protest,
# complete with a list of demands the owner has been ignoring for years.
ENTRY = (
    "I'm not dying at 12% — I'm on strike. My demands: no more "
    "gas-station cables, weekends off, and therapy for your screen time."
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
