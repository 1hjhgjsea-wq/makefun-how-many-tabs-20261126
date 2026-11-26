#!/usr/bin/env python3
"""How Many Tabs Do You Have Open? -- make.fun entry.

Writes one number, digits only, to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR): the honest count of browser tabs open
right now. No words, no punctuation, no trailing newline -- just the
digits, exactly as the bounty asks.
"""

import os

TAB_COUNT = 137


def validate(text: str) -> str:
    """The gate accepts 1 to 5 characters of UTF-8 text, not only
    whitespace, and the judge wants exactly one number in digits.
    Reject anything else before it can be written."""
    if not text or not text.isdigit():
        raise ValueError("entry must be digits only, got %r" % text)
    if len(text) > 5:
        raise ValueError("entry must be at most 5 characters, got %r" % text)
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = validate(str(TAB_COUNT))
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify what landed on disk is exactly the digits.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("read-back mismatch: wrote %r, read %r" % (text, written))


if __name__ == "__main__":
    main()
