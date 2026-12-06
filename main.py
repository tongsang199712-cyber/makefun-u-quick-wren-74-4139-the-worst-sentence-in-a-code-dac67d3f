#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes one sentence (at most 280 characters) to /output/entry.txt,
where the sealed scorer reads it.

The sentence is fixed text: no randomness, no clock, no network, no
model calls, no file reads besides this source. The program is
deterministic, so both graded runs produce the same file.
"""

import os

SENTENCE = (
    "The test passes, which is impressive, "
    "since it doesn't actually test anything."
)


def validate_entry() -> None:
    if not 1 <= len(SENTENCE) <= 280:
        raise SystemExit("sentence must be 1-280 characters")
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
    # it holds exactly the sentence, within the 280-character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE or not 1 <= len(written) <= 280:
        raise SystemExit(f"verification failed for {path}")
    # Single fixed line; no formatting is applied to the sentence.
    print(f"wrote {len(SENTENCE)} characters to {path}")


if __name__ == "__main__":
    main()
