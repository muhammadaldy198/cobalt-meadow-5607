# SPDX-License-Identifier: MIT
"""Writes the one-sentence dev horror story to /output/entry.txt."""
import os

STORY = "I tagged Friday's broken build latest, so Monday production restarted itself as hello-world."

def main():
    # ponytail: sandbox guarantees /output exists or is creatable; makedirs keeps local runs identical
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(STORY + "\n")

if __name__ == "__main__":
    main()
