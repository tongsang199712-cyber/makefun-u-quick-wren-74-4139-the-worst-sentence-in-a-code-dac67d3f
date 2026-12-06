#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes one sentence (at most 280 characters) to /output/entry.txt,
where the sealed scorer reads it. Deterministic: no randomness, no
clock, no network, no model calls, no file reads besides this source,
so both graded runs produce the same file.
"""

import os

# The 280-character gate for the entry sentence.
MAX_LENGTH = 280

# Sentence construction: a backhanded compliment ("The test passes,
# which is impressive") followed by the knife twist ("since it doesn't
# actually test anything") — the kind of line that makes a review
# thread go quiet.
SENTENCE = (
    "The test passes, which is impressive, "
    "since it doesn't actually test anything."
)


def validate_entry() -> None:
    """Check the fixed sentence against the entry rules."""
    if not 1 <= len(SENTENCE) <= MAX_LENGTH:
        raise SystemExit(f"sentence must be 1-{MAX_LENGTH} characters")
    if SENTENCE != SENTENCE.strip():
        raise SystemExit("sentence must not have leading or trailing whitespace")
    if "\n" in SENTENCE:
        raise SystemExit("sentence must be one line")


def main() -> None:
    validate_entry()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    # The grader collects outputs as another user: leave the file
    # readable by everyone.
    os.chmod(path, 0o644)
    # Verify the graded file before exiting: read it back and confirm
    # it holds exactly the sentence, within the character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE or not 1 <= len(written) <= MAX_LENGTH:
        raise SystemExit(f"verification failed for {path}")
    # Single fixed line; no formatting is applied to the sentence.
    print(f"wrote {len(SENTENCE)} characters to {path}")


if __name__ == "__main__":
    main()
