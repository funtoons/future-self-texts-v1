"""Texts From Your Future Self.

Writes one funny text message from the writer's future self to
/output/entry.txt. The text is fixed: the entry is the joke itself,
chosen by writing several candidates and keeping the one whose last
line reverses everything before it. No randomness, no network, no
clock: every run writes the same bytes.
"""

import os

ENTRY = (
    "Stop Googling your symptoms. I'm you in 2041. "
    "The headache was dehydration. "
    "The 3 a.m. search history is what killed us. "
    "The doctor read it out loud at my funeral."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    # Round-trip check: the file must hold exactly the entry, no extra
    # newline or whitespace, so the gate counts the same characters.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("entry.txt does not match the entry")


if __name__ == "__main__":
    main()
