# Notes

## What the learner knows
- Variables, if statements, print, and simple arithmetic.
- for loops over a list and over range(), and while loops with a condition; quiz 0001 covered these.
- Lists: indexing from 0, len(), and building a total in a loop.

## What they do not know yet
- Dictionaries: lesson 1 (lessons/0001-python-dictionaries.html) now teaches them, quiz 0002 is ready, nothing shown yet.
- Sets: not seen yet.

## Working notes
- Lesson 1 (O2) was built with a backpack-inventory analogy, a worked-example stepper first, and a fill-in-the-blank template, per PREFERENCES.md. Watch whether they mix up `for x in d` (keys) with values, and whether the off-by-one slips from quiz 0001 show up in dictionary loops.
- A cheat sheet is at cheatsheets/python-dictionaries.html.

## Where they get stuck
- Off-by-one mistakes: on quiz 0001 they expected range(len(names)) to reach index 3 (q5), and stopped tracing a while loop one pass early (q4).
- They picked a while loop for the right job but thought it was chosen because it is faster (q6).
