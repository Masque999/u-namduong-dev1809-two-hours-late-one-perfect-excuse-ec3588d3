#!/usr/bin/env python3
"""Write one short excuse text for a boss after oversleeping by two hours.

The whole entry is a single fixed message: believable enough to send in a
panic, ridiculous enough to be funny, and inside both limits the bounty
sets (at most 25 words, at most 180 characters). The output is fully
deterministic -- the same bytes on every run, no clock, no randomness,
no network.
"""

import os

MESSAGE = (
    "Sorry boss, just woke two hours late: my cat snoozed every alarm "
    "from atop my phone and looked so proud I applauded. Sprinting in now!"
)


def check(message):
    """Refuse to ship a message that breaks the bounty's own limits."""
    words = message.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"message must be 1-25 words, got {len(words)}")
    if not 1 <= len(message) <= 180:
        raise ValueError(f"message must be 1-180 characters, got {len(message)}")
    if message.strip() != message:
        raise ValueError("message must not carry leading or trailing space")
    if "\n" in message or "\r" in message:
        raise ValueError("message must stay on one line, like a sent text")
    return message


def main():
    text = check(MESSAGE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text + "\n":
        raise RuntimeError("entry.txt did not read back as written")


if __name__ == "__main__":
    main()
