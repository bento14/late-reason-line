#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today (make.fun).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 200
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The excuse is a mystery the speaker chose to sit with: a barista who
writes "good luck" where a name belongs clearly knows something, and
finding out what costs exactly as long as being late takes.
"""

import os
import sys

MAX_CHARS = 200

# The line in its three beats: the confession, the message on the
# cup, the sit-down. Revised from a 190-char draft: cut "stopped for
# coffee" (the cup says it), "had to" (sitting is funnier as a
# choice), "for a while" and "about my day" (the mystery is bigger
# unscoped); em dash after "late" for the read-aloud pause, and the
# sting lands last, on "didn't".
CONFESSION = "Sorry I'm late"
MESSAGE = 'the barista wrote "good luck" on my cup instead of my name'
SIT_DOWN = "so I sat down to figure out what she knew that I didn't."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s — %s, %s" % (CONFESSION, MESSAGE, SIT_DOWN)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
