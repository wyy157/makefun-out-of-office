"""Out of Office, Out of Patience — a one-line out-of-office auto-reply.

The whole entry is a single line that fits the make.fun gate
(1-160 characters, one line, written to /output/entry.txt).
"""

ENTRY = "Thank you for your message. I am currently out of office, recovering from 10,000 prompts asking me to write homework, wedding vows, and one ransom note."


def main():
    import os

    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Entry ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()
