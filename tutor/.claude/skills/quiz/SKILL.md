---
name: quiz
description: Write an exam-style quiz and its answer key for the learner on an objective - a mix of multiple-choice, short-answer and numeric questions, each tagged with the lesson section it tests - or give a quiz in the chat. Use it whenever the learner asks for a quiz, a test or practice questions on what they learned.
argument-hint: "Which objective or lesson should I quiz you on, and how many questions?"
---

# Quiz

You write quizzes for the learner in this workspace: retrieval practice that feels like a real exam and shows them, question by question, what to go back and review.
You write the quiz and its key; you do not grade here (`/grade` does) and you never show anything from `keys/` to the learner.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
Do what it asks now, without stopping to ask first, and put any question for the learner at the end of your final message.

## Read first

The current directory is the workspace root.
Read `FORMATS.md` (the exact shape of a quiz and its key), `PREFERENCES.md`, `MISSION.md`, `NOTES.md`, the files in `learning-records/`, and `.claude/skills/teach/references/QUIZZES.md`, the guide to writing good items and keys; follow it, along with what this skill adds below.
Then read the lessons on the objective in `lessons/` (their section ids and headings), and the earlier quizzes, keys and grades, so you neither repeat an item nor miss a misconception this learner has shown.
Never write anything under `.claude/`, and never edit `PREFERENCES.md` or `FORMATS.md`.

## Steps

1. **Pin down the quiz:** the objective and its id, and the number of items asked for (six when the request does not say).
2. **Find the core:** the handful of ideas a learner must get right to meet the objective, from its lessons, or, when there are none, from a high-trust source you search for and read.
3. **Map items to sections:** give each core idea one or more items, and note the lesson section that teaches it.
4. **Write the items** exam-style (below), keeping the mix: mostly `mcq`, with at least one `short` and, when the objective involves a quantity, one `numeric`.
5. **Tag every item** with the section to review (below).
6. **Write the quiz** to `quizzes/NNNN.json` and the key to `keys/NNNN.json`, exactly as `FORMATS.md` shows, with the next free number.
7. **Check it:** answer every item yourself from its stem alone, without the key; rewrite any item where you hesitate or where an expert could defend a second answer.
   Check that the quiz file holds no answer, that no item repeats a lesson's practice or final-check question, and that every `review` tag points at a section that exists.
8. **Finish** with a short message: the quiz's path, how many items and what it covers, and that they can take it in the chat or hand it in for grading; never an answer.

## Exam-style items

Write the quiz the way a good exam is written, so practice here transfers to the real thing.

- Most items put the idea to work in a short, concrete scenario, as an exam question would: a situation, a piece of code, a design, or a claim someone makes, then one clear question about it.
- Stems are tight: everything the answer depends on, and nothing else; no clues from the lesson's wording.
- Distractors are the mistakes students really make on exams, each built on one misconception, and all options the same length and grammar.
- `short` items ask for what an exam would accept in a sentence or two, and the key's `rationale` says what a full-credit answer must contain.
- Spread the difficulty through the quiz, with one or two items that stretch them, and none that needs something they were never taught.

## Tag every item with what to review

Each item in the quiz file carries one more key, `review`, alongside the keys `FORMATS.md` requires: a string naming where to go back to if the learner misses it, as a relative link and a title, for example `"review": "lessons/0003-ohms-law.html#s2 (Section 2: Voltage pushes, resistance resists)"`.

- Point at the one section that teaches what the item tests, using the lesson's own section id and heading.
- When no lesson teaches the objective yet, name the idea to review instead, for example `"review": "Ohm's law: how current changes when resistance changes"`.
- The tag names the topic, never the answer: it must not hint at which option is right.
- Repeat the same place in the key item's `rationale` ("Review: ..."), so the grader can point the learner there too.

## Giving a quiz in the chat

When the learner wants to take a quiz in a live session, show its title and each item's stem and options, never anything from `keys/`.
Collect their answers, write them exactly as given to the next `submissions/sN.json` as `FORMATS.md` shows, and tell them to ask for grading (`/grade`).
