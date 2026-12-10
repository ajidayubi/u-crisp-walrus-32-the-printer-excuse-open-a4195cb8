#!/usr/bin/env python3
"""Write one printer excuse line to /output/entry.txt.

The excuse has to land in a single spoken breath: it names the exact
moment the machine gives up, which is never a quiet Tuesday but always
the five panicked minutes before a deadline. A handful of candidate
lines is scored on that brief -- a fresh twist, a human voice, and no
borrowed stock material about toner or paper jams -- and the best one
is written out, deterministically, every run.
"""

import os

# Candidates a person might actually blurt out at a dead printer, each
# built on the same observation: the machine copes all week and folds
# only when the person in front of it is already folding.
CANDIDATES = [
    "The printer only fails under pressure, which is fair — so do I, "
    "and I waited until the deadline to introduce us.",
    "It printed fine all week, then saw me sprinting toward it with a "
    "deadline and played dead, like I taught it.",
    "The printer didn't break; it read the document, judged my time "
    "management, and chose not to participate.",
    "Apparently it has a strict policy against helping anyone who says "
    "'quick print' while visibly sweating.",
    "It works until I need it, then suddenly we're both having the "
    "same breakdown, and only one of us is plugged in.",
    "The printer is fine. It just heard me say 'this will only take a "
    "second' and took that as a threat.",
]

# Stock material every entrant reaches for; a line carrying it sounds
# borrowed before the punchline even arrives.
STOCK = ("toner", "paper jam", "error code", "retired", "union",
         "manager", "emotional leave", "test page", "cyan")
# Words that pin the failure to the worst possible moment, which is
# the whole brief: not broken in general, broken right now.
MOMENT = ("deadline", "pressure", "sprinting", "sweating", "second")
# A closing turn is where the laugh lives, so lines that end on the
# twist rather than trailing off earn their place.
TWISTS = ("introduce us.", "taught it.", "participate.", "threat.",
          "plugged in.")
MAX_CHARS = 160


def score(line):
    """Rank a candidate the way a comedy editor reading pairs would."""
    points = 0
    # The gate first: one line, 1 to 160 characters, nothing else.
    if not 1 <= len(line) <= MAX_CHARS or "\n" in line:
        return -1000
    # It must be about this printer failing at this moment.
    if "printer" in line.lower() or line.startswith("It "):
        points += 4
    points += 2 * sum(word in line.lower() for word in MOMENT)
    # A spoken voice: contractions and first person, not a slogan.
    points += 2 * sum(mark in line for mark in ("n't", "'quick",
                                                "'this", "we're"))
    if " I " in line or " me " in line:
        points += 2
    # End on the joke, never explain after it.
    if line.endswith(TWISTS):
        points += 4
    # Borrowed stock and shouting both flatten the laugh.
    points -= 4 * sum(word in line.lower() for word in STOCK)
    points -= 2 * line.count("!")
    # Long enough for a turn, short enough for one breath.
    if 85 <= len(line) <= 130:
        points += 3
    elif len(line) < 70:
        points -= 2
    return points


def best_line():
    """Pick the highest-scoring candidate; ties keep the earlier line."""
    return max(CANDIDATES, key=score)


def main():
    line = best_line()
    assert 1 <= len(line) <= MAX_CHARS and line.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
