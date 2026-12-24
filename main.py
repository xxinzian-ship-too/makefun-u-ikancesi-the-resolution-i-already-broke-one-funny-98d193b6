#!/usr/bin/env python3
"""Broken-resolution one-liner, rewritten by hand on 2026-12-24.

The joke goes to entry.txt under $MAKEFUN_OUTPUT_DIR (or
/output in the grader), gate-checked for length and blankness
before anything is written to disk.
"""
import os
import sys

JOKE = (
    "My resolution was no snacking after midnight, so at 12:01 I ate "
    "the cake standing up, in the dark, like a raccoon with a calendar "
    "loophole."
)
MAX_LEN = 160


def gate(text):
    if not text.strip():
        return "joke is empty"
    if len(text) > MAX_LEN:
        return f"joke is {len(text)} characters, over {MAX_LEN}"
    return None


def save(text):
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, "entry.txt")
    blob = (text + "\n").encode("utf-8")
    with open(destination, "wb") as stream:
        stream.write(blob)
    os.chmod(destination, 0o644)
    with open(destination, "rb") as stream:
        if stream.read() != blob:
            return "saved joke failed readback"
    print(f"saved entry.txt, {len(text)} characters")
    return None


def entrypoint():
    issue = gate(JOKE)
    if issue is None:
        issue = save(JOKE)
    if issue:
        print(issue, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(entrypoint())
