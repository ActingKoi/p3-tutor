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

When you start a subagent, wait for its result before the next step: its report comes back to you on its own, so never schedule a wakeup, sleep or poll while it works, and never end your turn while one is still running.

## Steps

1. **Pin down the quiz:** the objective and its id, and the number of items asked for (six when the request does not say).
2. **Find the core:** the handful of ideas a learner must get right to meet the objective, from its lessons, or, when there are none, from a high-trust source you search for and read.
3. **Map items to sections:** give each core idea one or more items, and note the lesson section that teaches it.
4. **Write the items** exam-style (below), keeping the mix: mostly `mcq`, with at least one `short` and, when the objective involves a quantity, one `numeric`.
5. **Tag every item** with the section to review (below).
6. **Draft the quiz and key** to `drafts/quiz-NNNN.json` and `drafts/key-NNNN.json`, exactly in the shapes `FORMATS.md` shows, with the next free number in `quizzes/`; never draft in `quizzes/` or `keys/`, which get the final files once, in step 8.
7. **Review loop, at most two passes:** hand the drafts to the `quiz-reviewer` subagent and wait for its report before going on.
   Its task message names both draft paths and the objective, and asks it to take the quiz from the stems alone and then run its five checks (difficulty, coverage, wording and misreadings, writing quality, alignment).
   Fix every finding in the drafts with the Edit or Write tool, never a shell command; if the verdict was `revise`, have the reviewer check the revised drafts again, and stop after the second review even if findings remain.
   A `ready` verdict ends the loop early.
8. **Write the final quiz and key once** to `quizzes/NNNN.json` and `keys/NNNN.json` with the Write tool, from the reviewed drafts, and keep the drafts where they are.
   Then write `review-records/NNNN-quiz.md`: for each pass, the reviewer's verdict and findings, what you changed for each, and any finding you left unfixed with the reason.
9. **Finish** with a short message: the quiz's path, how many items and what it covers, and that they can take it in the chat or hand it in for grading; never an answer.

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
