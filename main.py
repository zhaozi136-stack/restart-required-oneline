"""Restart Required to Update: The Honest One-Line Popup.

Entry program for the make.fun bounty of the same name. It writes
exactly one plain-text line to /output/entry.txt: the familiar
'Restart Required to Install Updates' notification, rewritten the
way it would read if it told the truth.

The setup names the cost up front -- forty unsaved tabs closing in
fifteen minutes, including the one tab that actually mattered.
The punchline is the contrast in who benefits from the restart:
the computer wakes up refreshed, and the person who lost the work
does not. That last short sentence is the sting, so it stands
alone at the end of the line.
"""

import os

# The entry line itself, kept in pieces so each beat is easy to
# check against the 199-character limit while editing.
OPENING = "Restart required to install updates."
COST = (
    "Your 40 unsaved tabs will close in 15 minutes "
    "\u2014 including the one you actually needed "
    "\u2014 and your computer will wake up refreshed."
)
PUNCHLINE = "You will not."

LINE = f"{OPENING} {COST} {PUNCHLINE}"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def check_line(line: str) -> None:
    """Fail loudly if the line would break the contest gate.

    The gate is one UTF-8 line of 1 to 199 characters, not only
    whitespace, so those are exactly the three things checked here
    before anything is written.
    """
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")


def main() -> None:
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
