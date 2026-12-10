#!/usr/bin/env python3
"""Funniest one-line excuse for being late: emit a single line.

Six candidates weighed against the published judge brief, in its
order (a one-line late excuse, funnier, more human, more original,
drier / more specific / more surprising than a template):
  A rehearsed an excuse in the shower until it expired, so this is
    the replacement - clever and meta, but the laugh is in the
    wordplay rather than a scene anyone has lived.
  B left early, arrived so early I went home to wait, then did the
    math wrong twice - a clean loop, yet "did the math wrong" is a
    soft landing and going home strains belief.
  C put the keys somewhere safe; excellent at keeping secrets from
    myself - human, but lost keys is a well-worn beat and the tail
    explains the joke.
  D a shortcut I know by heart, and my heart has been guessing for
    years - dry and original, though it drifts toward a driving
    line and nobody in it does anything.
  E checked the front door was locked four times, unlocked it on
    the fifth - the self-defeating ritual itself, but opening on
    "front door" spent words the spoken apology uses better.
  F "Sorry, I checked the door was locked four times; on the fifth
    I unlocked it to be sure, and the count restarted." Selected:
    unmistakably an excuse said to someone's face, a specific
    four-then-fifth ritual many people recognise, the turn is the
    teller sabotaging his own check, and "the count restarted"
    ends it dry, with the delay still running. No cat, no traffic,
    no alarm clock.
"""
import os

LINE = (
    "Sorry, I checked the door was locked four times; on the fifth "
    "I unlocked it to be sure, and the count restarted."
)


def check(line: str) -> None:
    """Hold the line to the competition gate before writing it.

    The gate is UTF-8 text of 1 to 120 characters, one line, not
    only white space. The trailing newline is counted too, so the
    file stays inside 120 characters however the scorer measures.
    """
    if not 1 <= len(line) + 1 <= 120:
        raise ValueError(f"file would be {len(line) + 1} characters, gate is 1-120")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-blank line")
    if "locked four times" not in line or "count restarted" not in line:
        raise ValueError("the ritual and its restart are the joke; keep both")


def main() -> None:
    check(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
