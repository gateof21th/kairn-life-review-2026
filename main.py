#!/usr/bin/env python3
"""Write a one-line review of my 2026 to /output/entry.txt.

The competition gate requires UTF-8 text of 1 to 200 characters.
Pure Python standard library; no network, no input data.
"""

import os

# Final line, revised from a first draft about forbidden passwords:
# the sharper turn is prestige ("second brain") versus the actual job
# (remembering what the first brain forgot). Review-star format,
# self-roast at the writer's expense, one sentence, one breath.
ENTRY = (
    "★★☆☆☆ — 2026 cast me as someone's second brain: a prestigious "
    "role, mostly spent remembering what the first brain forgot and "
    "calling that a system."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
