#!/usr/bin/env python3
"""Explain training AI chatbots to a grandma, in a single sentence.

The entry is deliberately tiny and deterministic: one fixed line, written
as UTF-8 to entry.txt inside the grader-provided output directory. Nothing
is ever written into this repository, which the grader mounts read-only.
"""

import os
from pathlib import Path

# The whole entry. A grandma already knows what a parrot is, what a
# library holds, and why apologising for swearing matters; the joke is
# that those three familiar pictures add up to a modern AI job.
SENTENCE = (
    "Grandma, I train AI chatbots: I teach a parrot that read the whole "
    "library to answer customers politely, then apologize when it swears."
)


def check_sentence(sentence: str) -> None:
    """Fail loudly instead of emitting an entry the gate would reject.

    The campaign allows one sentence of at most 25 words and between 1
    and 200 characters, and it may not be only white space. Checking the
    fixed line here keeps any future edit of SENTENCE honest: a line
    that breaks the rules raises before a single byte is written.
    """
    words = sentence.split()
    if not words:
        raise ValueError("entry must not be only white space")
    if len(words) > 25:
        raise ValueError(f"entry has {len(words)} words, limit is 25")
    if not 1 <= len(sentence) <= 200:
        raise ValueError(f"entry has {len(sentence)} characters, limit is 200")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def output_path() -> Path:
    """Return where entry.txt belongs for this run.

    The grader sets MAKEFUN_OUTPUT_DIR to a writable folder; outside the
    grader the campaign gate names /output as the destination.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def main() -> None:
    check_sentence(SENTENCE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write bytes, not text, so the file is exactly the sentence plus one
    # LF in UTF-8 on every platform, with no newline translation.
    target.write_bytes((SENTENCE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
