"""The Dog Reviews the Mailman.

Writes one funny one-line review, in a dog's voice, to /output/entry.txt
(and a local copy ./entry.txt). Stdlib only.
"""

import os

LINE = (
    "He rattles my gate, yells through the slot, and runs off before "
    "I can say hello. One star - but the biscuit he dropped yesterday "
    "buys him one more visit."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars"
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
