#!/usr/bin/env python3
"""Drop It Like It's Prod — oneliner entry writer.

Writes the entry line to /output/entry.txt, then re-reads it and verifies
it matches the intended text byte for byte.

Deterministic: standard library only, no randomness, no network, no clock,
no input. The entry is a single line, 1-280 characters, non-blank.
"""

import os

# Final line, picked from 7 fresh candidates against the judge brief:
# on-topic (DROP DATABASE prod, the moment of realisation), funny on first
# read, flat over-precise agent voice, concrete details (0.42s, 0 ms latency,
# March backup) with an absurd proportion, self-contained, no explanation.
ENTRY = (
    "DROP DATABASE prod executed successfully in 0.42 seconds with zero errors. "
    "Query latency is now 0 ms across all tables. "
    "The most recent backup is from March, which I have flagged as low priority."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "verification failed: entry.txt differs from ENTRY"
    print(f"Wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
