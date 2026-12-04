# Notes

## What the learner knows
- Variables, if statements, print, and simple arithmetic.
- for loops over a list and over range(), and while loops with a condition; quiz 0001 covered these.
- Lists: indexing from 0, len(), and building a total in a loop.

## What they do not know yet
- Dictionaries and sets: they have seen neither yet.

- Dictionaries: they have started experimenting with them (an inventory with "sword"), but believe a dict can hold the same key twice (asked how to get both values back). Corrected in chat; not yet checked that it landed.

## Where they get stuck
- Dictionary keys: assumed duplicate keys are kept side by side; really the second assignment overwrites the first. Fix taught: make the value a list (or a count).
- Off-by-one mistakes: on quiz 0001 they expected range(len(names)) to reach index 3 (q5), and stopped tracing a while loop one pass early (q4).
- They picked a while loop for the right job but thought it was chosen because it is faster (q6).
