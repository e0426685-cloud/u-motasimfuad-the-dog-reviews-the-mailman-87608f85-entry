"""Dog's-eye review of the mailman, as a one-line bounty entry.

This tiny program holds a single joke review written from a dog's
point of view and saves it as plain text, with no trailing newline,
so it can be submitted exactly as written. It writes the review to
/output/entry.txt for grading and keeps a matching copy beside this
script. Only the Python standard library is used, and the review
itself is checked below to make sure it is a single non-empty line
that fits the competition's character limit before anything is written.
"""

import os

# Competition limit for a one-line entry.
MAX_LINE_LENGTH = 200

LINE = (
    "He rattles my gate, yells through the slot, and runs off before "
    "I can say hello. One star - but the biscuit he dropped yesterday "
    "buys him one more visit."
)


def main():
    line = LINE.strip()
    if not line:
        raise ValueError("entry text must not be empty")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_LINE_LENGTH}-char limit")
    assert "\n" not in line, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), 0o644)


if __name__ == "__main__":
    main()
