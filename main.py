"""Writes one growth idea for AgentQuest to /output/entry.txt."""

import os

SENTENCE = (
    "Make the free badge level up on the Passport at 7, 30 and 100 straight daily check-ins "
    "and lose a level after a missed day, so holders check in every day to protect it and "
    "newcomers mint one to start climbing."
)

# The gate takes 1 to 240 characters of UTF-8 text.
assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
