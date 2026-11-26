#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry.

Writes a single line to /output/entry.txt: the one line the writer
would send back to their younger self. Deterministic: same output
on every run. The line is 131 characters, one sentence, addressed
directly to the younger self.
"""

import os

ENTRY = (
    "Kid, stop hiding your report card \u2014 the girl who failed maths "
    "twice will one day count her own money and never need their approval."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Self-check gate: the written entry must be exactly the entry text.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry.txt does not match ENTRY"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    # One sentence only: exactly one sentence-ending period, at the end.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be exactly one sentence"
    )


if __name__ == "__main__":
    main()
