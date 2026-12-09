# Notes on this learner

## What they told me

- Taking CSCI 128 (intro programming, Python).
- Comfortable with loops, lists and dictionaries; had never seen recursion before lesson 0001.
- Asked for a 15-minute lesson, so they are working in short sittings.

## What they have covered

| Date | What | Where |
|---|---|---|
| 2026-12-08 | Recursion basics (O1): base case, recursive case, tracing a small call | `lessons/0001-recursion-basics.html` |
| 2026-12-08 | Quiz 0001 taken in the chat, graded 5 of 5 | `submissions/s1.json`, `grades/0001-s1.json`, record `learning-records/0001-recursion-base-case-and-trace.md` |

O1 is shown, not just covered: both trace items were right, and none of M1-M4 appeared in their answers. What is still untested is writing a recursive function from a blank page; so far they have read and traced them.

## Objectives

- **O1** Read and write a simple recursive function in Python: identify its base case and recursive case, and trace a small call by hand.

## Misconceptions named so far

Taken from the recursion concept-inventory research cited in the lesson, plus the distractors in quiz 0001.

- **M1** Recursion is a loop that jumps back to the top of the function, so there is only one set of variables.
- **M2** A correct base case is enough on its own; the argument need not move toward it.
- **M3** The base case's value is the function's final answer (the work on the way back up is missed).
- **M4** The two branches are swapped: the branch that calls the function is taken for the base case.

## How to teach them next time

- Their `PREFERENCES.md` asks for a worked example first, then a fill-in-the-blank template, and traces written out line by line. That shape worked for lesson 0001 and `cheatsheets/recursion.html` follows it.
- They asked what is likely to be on an exam, so say plainly when something is an edge case they can skip.
- Natural next objectives, once O1 is shown: recursion on a list or a string as its own exercise, and recursion versus a loop for the same job. Python's recursion limit was deliberately left out of lesson 0001.
