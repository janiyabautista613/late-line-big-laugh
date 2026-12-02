#!/usr/bin/env python3
"""Late Line, Big Laugh — one funny excuse for being late to work.

Writes a single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR),
then reads the file back and verifies the bytes on disk are exactly
the line, so a truncated write, wrong encoding or stray byte can
never reach the judge silently.

Candidate excuses drafted (pass 1):
  1. "Sorry I'm late — I got pulled over for speeding to work, and
     had to explain to the officer that I was only speeding because
     I was late."  (nice self-defeating logic, but a known joke shape)
  2. "Sorry I'm late — my train actually arrived on time, so I
     assumed it was the wrong one and waited for the next."
     <-- picked: inverts the stock "train was late" excuse, fresh,
     straight-faced, lands cold with no setup.
  3. "Sorry I'm late — my alarm clock filed for overtime and I had
     to negotiate."  (cute, but the joke is the pun, not the excuse)
  4. "I left early, but my GPS kept rerouting me to 'the scenic
     route', which I now know is just a field."  (too long, soft end)
  5. "Sorry I'm late — the lift broke down between floors, so I had
     to finish the meeting with the stranger inside it first."
     (funny image, but reads like a general joke, not an excuse)

Pass 2 revision of the picked line (applied): dropped "actually"
(tighter — the surprise lands harder without the wink); "arrived
on time" stays, because the whole joke is a train being on time.
Final: "Sorry I'm late — my train arrived on time, so I assumed it
was the wrong one and waited for the next." (101 chars, verified
against the 140-character gate in main().)
"""

import os
import sys

LINE = "Sorry I'm late \u2014 my train arrived on time, so I assumed it was the wrong one and waited for the next."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    expected = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    # Read-back verification: the file on disk must be exactly the line.
    with open(path, "rb") as f:
        written = f.read()
    if written != expected:
        raise SystemExit(
            "entry.txt verification failed: written bytes do not match "
            f"the line ({len(written)} bytes on disk, {len(expected)} expected)"
        )
    text = written.decode("utf-8")
    if not 1 <= len(text) <= 140 or not text.strip():
        raise SystemExit(
            f"entry.txt gate failed: {len(text)} characters, must be 1-140 non-blank"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
