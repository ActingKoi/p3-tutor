# Notes

## What the learner knows
- Variables, if statements, print, and simple arithmetic.
- for loops over a list and over range(), and while loops with a condition; quiz 0001 covered these.
- Lists: indexing from 0, len(), and building a total in a loop.

## What they do not know yet
- Dictionaries and sets: they have seen neither yet.

## Interests and asks
- Asked (session after quiz 0001) how CPython implements dicts internally: probing, compact ordering, resizing. MISSION.md lists "how Python works internally" as out of scope, so I gave a short true answer and offered /teach on dictionary basics first. They want depth; revisit once dict basics are solid.

## Where they get stuck
- Off-by-one mistakes: on quiz 0001 they expected range(len(names)) to reach index 3 (q5), and stopped tracing a while loop one pass early (q4).
- They picked a while loop for the right job but thought it was chosen because it is faster (q6).
