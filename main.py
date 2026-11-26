"""Dog's-eye review of the mailman, as a one-line bounty entry.

This tiny program holds a single joke review written from a dog's
point of view and saves it as plain text, with no trailing newline,
so it can be submitted exactly as written. It writes the review only
to the grader output directory (MAKEFUN_OUTPUT_DIR when set, else
/output/entry.txt) and never writes anything next to this script, so
it still exits cleanly when the repository is mounted read-only at
grade time. Only the Python standard library is used, and the review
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
    # Write ONLY to the grader output directory. The repository may be
    # mounted read-only at grade time, so nothing is ever written next
    # to this script or anywhere else in the repo.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
