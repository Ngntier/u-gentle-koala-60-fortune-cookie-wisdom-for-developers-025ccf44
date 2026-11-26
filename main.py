"""Fortune Cookie Wisdom for Developers.

A fortune cookie says one small, wry truth in a single sentence; this
entry follows the same shape for a software developer. The joke lands on
the second clause: the "temporary" fix outlives the people who shipped it
and eventually comes back to its author.

Gate rules enforced before writing:
- one line, one sentence, no leading/trailing whitespace, no control chars
- at most 120 characters, valid UTF-8
- output is exactly the entry text, no trailing newline

Writes the entry to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
"""

import os

ENTRY = "The 'temporary' fix you ship today will outlive three teams \u2014 and someday, it will be yours to maintain."

MAX_CHARS = 120


def validate(text):
    """Check the entry against the competition gate rules."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) != len(text.strip()):
        raise ValueError("entry must not have leading or trailing white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    body = text.rstrip(".!?")
    if any(ch in ".!?" for ch in body):
        raise ValueError("entry must be a single sentence")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # must be valid UTF-8 text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars, %d bytes)" % (out_path, len(ENTRY), len(ENTRY.encode("utf-8"))))


if __name__ == "__main__":
    main()
