#!/usr/bin/env python3
"""Turn $25 into more in 7 days: one-line plan.

Writes a single-line plan to /output/entry.txt, atomically.
Standard library only. No network, no environment reads, no randomness.
"""

import os

ENTRY = (
    "Snag a used carpet cleaner for $25 on Facebook Marketplace, "
    "clean six neighbours' rugs at $25 each over the weekend for $150, "
    "and if nobody books, resell it for $20."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not os.path.isdir(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        os.chmod(OUTPUT_DIR, 0o755)
    tmp_path = os.path.join(OUTPUT_DIR, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
