#!/usr/bin/env python3
"""Drafts — one original poem, written to /output/entry.txt.

Pure standard library. Deterministic: every run writes identical bytes.
No network, no randomness, no input files.
"""

import os

POEM = """Save Draft?

Your orchid bloomed on the kitchen sill,
the one you swore would outlive us both.
I water it every Sunday, the way I write to you:
faithfully, and to no reply.

This morning I took the photo and typed:

Mum, look. It finally opened.
You were right.

My thumb hovered over Send,
then remembered your cup by the sink,
upside-down since spring, your number
still on my bill,
ringing a phone in a dark drawer.
So I saved it with the others —
three years of soup, weather, birthdays,
drafts now longer than our last conversation.
The phone asks: Save draft?
It never asks why I always say yes.
"""

OUTPUT_PATH = os.environ.get("POEM_OUTPUT_PATH", "/output/entry.txt")


def main():
    text = POEM
    if not text.endswith("\n"):
        text += "\n"
    if not (1 <= len(text) <= 1000):
        raise SystemExit("poem must be 1-1000 characters, got %d" % len(text))
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
