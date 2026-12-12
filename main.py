"""Restart Required to Update: The Honest One-Line Popup.

Writes exactly one line (<=199 chars) to /output/entry.txt:
the 'Restart Required to Install Updates' notice, rewritten as
brutally honest and painfully relatable as possible. The joke is
the contrast: the computer wakes up refreshed, you do not.
"""

import os

LINE = (
    "Restart required to install updates. "
    "Your 40 unsaved tabs will close in 15 minutes "
    "\u2014 including the one you actually needed "
    "\u2014 and your computer will wake up refreshed. "
    "You will not."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
