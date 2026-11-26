#!/usr/bin/env python3
"""The Excuse That Almost Works.

Writes the one line a gamer texts the boss to skip work on GTA 6
launch week to /output/entry.txt. Stdlib only, deterministic, no
network, no model.
"""
import os
import sys

MAX_CHARS = 140
MAX_WORDS = 20

SETUP = "The boiler engineer can only come this morning,"
OBLIGATION = "so I have to let him in"
CLOSE = "and will catch up tonight."


def compose_text():
    """Assemble the excuse from its three clauses, in reading order."""
    return " ".join([SETUP, OBLIGATION, CLOSE])


def check_excuse(text):
    """Return a list of gate violations; empty list means the text passes."""
    problems = []
    if not isinstance(text, str):
        return ["entry must be text"]
    if not text.strip():
        problems.append("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if len(text) > MAX_CHARS:
        problems.append("entry is %d chars, over the %d limit"
                        % (len(text), MAX_CHARS))
    if len(text.split()) > MAX_WORDS:
        problems.append("entry is %d words, over the %d limit"
                        % (len(text.split()), MAX_WORDS))
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8 text")
    return problems


def main():
    text = compose_text()
    problems = check_excuse(text)
    if problems:
        for problem in problems:
            print("gate failed: %s" % problem, file=sys.stderr)
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
