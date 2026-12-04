# Notes

## What the learner knows
- Variables, if statements, print, and simple arithmetic.
- for loops over a list and over range(), and while loops with a condition; quiz 0001 covered these.
- Lists: indexing from 0, len(), and building a total in a loop.

## What they do not know yet
- Dictionaries and sets: they have seen neither yet.

- Has started using dictionaries in their own game code (inventory = {"sword": 1, "potion": 3}) and knows the item: count shape.

## Where they get stuck
- Believed `x in dict` checks the values (e.g. `3 in inventory` meaning "do I have 3 of something"). It checks keys. Corrected in chat on 2026-12-03; not yet confirmed fixed.
- Off-by-one mistakes: on quiz 0001 they expected range(len(names)) to reach index 3 (q5), and stopped tracing a while loop one pass early (q4).
- They picked a while loop for the right job but thought it was chosen because it is faster (q6).
