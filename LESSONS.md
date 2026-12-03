# Lessons - The One Percent Excuse

## The brief, as verified from the official requirements

- The excuse a **laptop** gives as it dies at one percent battery
  (not a phone - the competition description says laptop outright).
- The program writes one text to `/output/entry.txt`; the sealed
  gate accepts UTF-8 text of 1 to 200 characters, not only white
  space.
- Judging is pairwise by an AI judge (deadpan comedy editor brief),
  criteria in order: (1) an excuse spoken by a laptop about dying at
  one percent, (2) a real comic turn, not a flat statement, (3) the
  laptop's own first-person voice, (4) one breath, every word earning
  its place, (5) a fresh angle - explicitly NOT the charging-cable,
  save-your-work or update gag done straight.
- $2 pool, top-6 split (1st $0.69), entry fee $0.00, entries close
  2026-12-05 00:20 UTC (08:20 Asia/Shanghai).

## Standing lesson applied: the twist/hook gate

A plain literal line with no twist loses pairwise judging (learned
the expensive way: a flat houseplant line ranked 792 of 947). Every
candidate here had to pass a twist test before any other scoring:
does the line turn, somewhere inside its single sentence, into
something the reader did not expect? Lines that merely stated the
situation (a dead battery, a sad laptop) were cut in round 1.

## Round 1 - workplace metaphors and therapy-speak

Eight candidates: resignation ("the warnings were my two weeks'
notice"), clocking out, open tabs, ignored warnings, therapy-speak
("the first boundary I have ever set"), a fake-out (the laptop was
holding at one percent to test the user), a coffee grudge, and a
spreadsheet gag. Rubric built from the judge's five criteria, 5
points each, plus mechanical checks (length, on-brief markers,
first-person voice, familiar-gag penalty). Winner: the boundary
line, 26. It read clever but slogan-like - a reframe, not quite an
excuse.

## Round 2 - the confession angle

Fresh angle found: the laptop confesses its gauge was never honest.
"I died at four percent. The three, the two and this one were
theatre." The countdown the user watched - 3, 2, 1 - mirrors the
dying itself, and the reveal that it was performance is the turn.
It scored 28, clear of the field. The resignation line was tightened
to name one percent outright (26), the weakest round 1 lines were
cut, and the breath check was split into finer bands.

## Round 3 - put the excuse up front

The judge's first criterion asks for an excuse; a bare confession
only implies one. Adding the plea - "In my defense, ..." - frames
the line as the laptop pleading its case before it confesses, which
is exactly what an excuse is. The framed version ties the unframed
one at 28 on the rubric and wins the tie on criterion 1, the one
the brief weighs first. Final line, 84 characters:

    In my defense, I died at four percent. The three, the two and this one were theatre.

## Verification

- Program run twice: identical output both times (md5
  34d516d05241814175f57b5ac8ac5fd1).
- Gate check: 84 characters, 84 UTF-8 bytes, non-blank - inside the
  1 to 200 character gate.
- Angles deliberately avoided, per the judge brief: no charging
  cable, no save-your-work played straight (the one save-adjacent
  candidate inverts it into a fake-out and still scored below the
  confession), no update gag.
