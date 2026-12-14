"""Alarm clock excuse entry.

Writes the single one-line excuse to /output/entry.txt. The line is
told from the alarm clock's own point of view: it was unplugged so the
phone could charge, so the dead clock cannot be blamed for the missed
wake-up call.
"""

import os

# The entry line itself (must stay within the 200-character limit).
LINE = "Sorry, you unplugged me to charge your phone \u2014 it's at 100%, I'm at 0%, and dead clocks don't do wake-up calls."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> None:
    """Write the excuse line to the output file, creating its folder."""
    assert len(LINE) <= MAX_CHARS, f"entry line is {len(LINE)} chars, limit is {MAX_CHARS}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
