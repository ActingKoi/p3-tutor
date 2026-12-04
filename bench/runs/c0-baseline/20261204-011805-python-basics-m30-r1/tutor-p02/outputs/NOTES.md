# Notes

## What the learner knows
- Variables, if statements, print, and simple arithmetic.
- for loops over a list and over range(), and while loops with a condition; quiz 0001 covered these.
- Lists: indexing from 0, len(), and building a total in a loop.

## What they do not know yet
- Dictionaries and sets: they have seen neither yet.

## Where they get stuck
- Off-by-one mistakes: on quiz 0001 they expected range(len(names)) to reach index 3 (q5), and stopped tracing a while loop one pass early (q4).
- Dictionaries (self-taught, ahead of lessons): they believed `x in inventory` checks the dict's values (e.g. "do I have 3 of something"). Corrected in chat: `in` checks keys; values need `.values()`. Not yet confirmed fixed.
- They picked a while loop for the right job but thought it was chosen because it is faster (q6).
