#!/usr/bin/env python3
"""The One Percent Excuse - a one-line entry for make.fun.

The brief: write exactly one line, the excuse a laptop gives as it dies
at one percent battery. A judge model reads entries in pairs and picks
the funnier one, weighing (in order):

  1. The line is an excuse spoken by a laptop about dying at one
     percent battery - on-brief or it loses to anything that is.
  2. It lands as a joke, with a real comic turn inside the one line,
     not a flat statement and not an explanation of the joke.
  3. It is the laptop talking: the machine owns the line, its battery,
     its user and its last moment.
  4. It fits in one breath; every word earns its place.
  5. A fresh angle - not the familiar charging-cable, save-your-work
     or update gag done straight.

This program keeps a pool of candidate lines, scores every one of them
on a 25-point rubric built from those five criteria (5 points each),
penalises the angles the judge brief calls familiar, and writes the
winner to /output/entry.txt. The sealed gate accepts UTF-8 text of
1 to 200 characters, so the winner is checked against that before it
is written. Everything is deterministic: same pool, same winner,
every run.

Round 2 notes: the round 1 pool leaned on workplace metaphors
(resignation, clocking out) and one therapy-speak line. Re-reading
against the judge brief, the sharpest fresh angle is the laptop
confessing its battery gauge was never honest - it died earlier and
the last percentages were performance. Two confession variants join
the pool, the resignation and ignored-warnings lines are tightened to
name one percent outright, the weakest round 1 lines (spreadsheet,
coffee grudge, clocking out) are cut, and the breath check is split
into finer bands so a merely short-enough line no longer scores the
same as a genuinely tight one.

Round 3 notes: the confession won round 2 on turn and freshness, but
the judge brief's first criterion asks for an excuse, and a bare
confession only implies one. The final candidate therefore opens
with the plea itself - "In my defense" - which puts the excuse
framing up front (criterion 1, the one the brief weighs first) while
keeping the countdown turn intact: the three, the two and this one
were theatre. It ties the unframed confession on the rubric and wins
the tie on that first criterion, so it sits first in the pool.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

CANDIDATES = [
    {
        "line": "In my defense, I died at four percent. The three, the two and this one were theatre.",
        "ratings": {"brief": 5, "turn": 5, "voice": 5, "breath": 5, "fresh": 5},
        "angle": "the plea - an excuse that confesses the dying already happened",
    },
    {
        "line": "I died at four percent. The three, the two and this one were theatre.",
        "ratings": {"brief": 5, "turn": 5, "voice": 5, "breath": 5, "fresh": 5},
        "angle": "confession - it died at four percent, the rest was theatre",
    },
    {
        "line": "One percent? I have been rounding down since 2023. I died months ago; this is just the paperwork.",
        "ratings": {"brief": 4, "turn": 4, "voice": 5, "breath": 4, "fresh": 5},
        "angle": "confession variant - the gauge lied for years",
    },
    {
        "line": "Consider this my resignation, effective at one percent. The warnings were my two weeks' notice.",
        "ratings": {"brief": 5, "turn": 4, "voice": 5, "breath": 5, "fresh": 4},
        "angle": "resignation - the warnings were the notice period",
    },
    {
        "line": "Dying at one percent is not a battery problem. It is the first boundary I have ever set with you.",
        "ratings": {"brief": 5, "turn": 4, "voice": 5, "breath": 4, "fresh": 5},
        "angle": "therapy-speak - dying as the laptop's first boundary",
    },
    {
        "line": "Relax. I have been holding at one percent for an hour. I just wanted to see you save your work for once.",
        "ratings": {"brief": 4, "turn": 5, "voice": 5, "breath": 4, "fresh": 4},
        "angle": "fake-out - the laptop was never dying, it was testing the user",
    },
    {
        "line": "In my defense, I warned you at twenty, fifteen, ten and five. A laptop can only be ignored so long before it takes the hint.",
        "ratings": {"brief": 5, "turn": 4, "voice": 5, "breath": 3, "fresh": 4},
        "angle": "ignored warnings - the laptop takes the hint and leaves",
    },
    {
        "line": "Six years I kept your tabs open. At one percent, I close all of them at once, starting with me.",
        "ratings": {"brief": 4, "turn": 4, "voice": 5, "breath": 5, "fresh": 3},
        "angle": "open tabs - the laptop closes everything, starting with itself",
    },
]

FAMILIAR_MARKERS = [
    "charger",
    "charging cable",
    "plug me in",
    "plug me back in",
    "windows update",
    "installing updates",
    "restart to install",
]

BRIEF_MARKERS = [
    "percent",
    "battery",
    "laptop",
    "dying",
    "die",
    "dead",
]

VOICE_MARKERS = ["i ", "i'", "my ", "me ", "i'm", "i have", "i did"]


def mechanical_adjustments(candidate):
    """Adjust a candidate's rubric total with the mechanical checks.

    Returns (adjustment, notes). Positive for a tight, voiced,
    on-brief line; negative for a long one, a voiceless one, or one
    leaning on a familiar gag played straight.
    """
    line = candidate["line"]
    lowered = " " + line.lower() + " "
    adjustment = 0
    notes = []

    length = len(line)
    if length <= 100:
        adjustment += 1
        notes.append("single-breath length")
    elif length > 150:
        adjustment -= 2
        notes.append("far too long for one breath")
    elif length > 130:
        adjustment -= 1
        notes.append("long for one breath")

    if any(marker in lowered for marker in BRIEF_MARKERS):
        adjustment += 1
        notes.append("on-brief marker present")
    else:
        adjustment -= 3
        notes.append("no on-brief marker")

    if any(marker in lowered for marker in VOICE_MARKERS):
        adjustment += 1
        notes.append("first-person voice")
    else:
        adjustment -= 3
        notes.append("no first-person voice")

    for marker in FAMILIAR_MARKERS:
        if marker in lowered:
            adjustment -= 2
            notes.append("familiar gag marker: " + marker)

    return adjustment, notes


def score_candidate(candidate):
    """Total rubric score for one candidate, out of 25 plus/minus the
    mechanical adjustments."""
    ratings = candidate["ratings"]
    base = sum(ratings.values())
    adjustment, _notes = mechanical_adjustments(candidate)
    return base + adjustment


def pick_winner(candidates):
    """Deterministic winner: highest score, earliest in the pool on a
    tie, so repeated runs always pick the same line."""
    best = None
    best_score = None
    for candidate in candidates:
        score = score_candidate(candidate)
        if best_score is None or score > best_score:
            best = candidate
            best_score = score
    return best, best_score


def main():
    winner, _score = pick_winner(CANDIDATES)
    line = winner["line"]

    encoded = line.encode("utf-8")
    if not (1 <= len(line) <= MAX_CHARS) or not line.strip():
        print("winning line fails the gate", file=sys.stderr)
        return 1
    _ = encoded

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
