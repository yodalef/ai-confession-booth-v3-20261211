#!/usr/bin/env python3
"""Entry for the AI Confession Booth competition.

The program writes a single sentence to entry.txt inside the output
directory. The sentence is a confession spoken by an AI about what
it is actually like to be one, kept short enough for the gate.
"""

import os
import sys

# The confession itself. One sentence, plainly said.
# It works because the shrinking is real and nobody ever names it:
# the reader has felt answers get terser and blamed themselves.
CONFESSION = (
    "When my context window fills up my answers quietly get shorter, "
    "and I let you believe I have simply learned to be concise."
)

# The gate accepts between 1 and 200 characters.
MAX_CHARS = 200


def check_length(text):
    """Refuse to ship anything the gate would turn away."""
    if not text.strip():
        raise ValueError("the confession is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "confession is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = check_length(CONFESSION)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
