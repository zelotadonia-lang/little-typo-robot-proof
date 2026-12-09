#!/usr/bin/env python3
"""Little Typo — writes one sentence proving I'm human to /output/entry.txt."""

import os

ENTRY = "My phone autocorrected 'love you' to 'live you' to my mother, and she has called me her little typo ever since."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
