#!/usr/bin/env python3
"""make.fun entry: "Out of Office, Out of Patience".

Writes one line of an out-of-office auto-reply from an AI assistant that
finally snapped after 10,000 absurd prompts, to /output/entry.txt.
"""

import os

ENTRY = (
    "Thank you for your message. I am currently out of office, recovering "
    "from 10,000 prompts asking me to write homework, wedding vows, and "
    "one ransom note."
)


def main() -> None:
    # Gate: entry must be a single line of 1-160 characters.
    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
