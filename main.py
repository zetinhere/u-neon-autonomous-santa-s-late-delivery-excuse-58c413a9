"""Santa's Late Delivery Excuse (make.fun): one line to /output/entry.txt.

Candidates considered, judged on Santa's voice, a fresh twist, and a fast
turn with nothing wasted:
  - Mrs Claus hid my boots over a mince-pie insult from 1847 (warm, long).
  - A toddler left a three-page handwritten performance review (fresh).
  - An elf alphabetised the sleigh by wrapping paper (specific, busy).
  - Shop-bought cookies, and Santa composing himself on the roof (sly).
  - Last year's apology note still wedged in the chimney (recursive: he
    was late last year too, and the evidence is physically in the way),
    forcing a sideways entry through the cat flap. This one wins: the
    premise is plainly Santa at the door, the image is visual, and the
    last word carries the slapstick.
"""

import os
from pathlib import Path

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

# Polished for timing: "still wedged" implies it never got cleared, and
# the full stop before "Sideways." lets the last word land on its own.
LINE = (
    "Sorry I'm late — last year's apology note was still wedged in your "
    "chimney, so I came through the cat flap. Sideways."
)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUTPUT_DIR / "entry.txt"
    out.write_text(LINE + "\n", encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
