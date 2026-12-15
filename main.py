#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today (make.fun).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 200
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

v2: v1 (a barista writing "good luck" instead of a name) fell from
701/4669 to 1909/6148 between rounds — clever, but the delay was
voluntary. This excuse is an external blocker with a power move in
it: a goose that takes the crosswalk, makes eye contact, and slows
down like a taxpayer. You do not argue with a resident.
"""

import os
import sys

MAX_CHARS = 200

# The line in its beats: confession, blocker, escalation, sting.
# Revised from a 178-char draft: cut "I was stuck behind" ("took the
# crosswalk" says it), "crossing the street in the", "looked right
# at me and then it" -> "made eye contact, and", and "owned the
# place and" (taxes claims ownership more funnily); em dash after
# "late" for the read-aloud pause, sting last on "here".
CONFESSION = "Sorry I'm late"
BLOCKER = "a goose took the crosswalk"
ESCALATION = "made eye contact"
STING = "slowed down like it paid taxes here."


def build_line():
    """Join the beats into the single entry line."""
    return "%s — %s, %s, and %s" % (CONFESSION, BLOCKER, ESCALATION, STING)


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
