---
name: grade
description: Grade the learner's answers to a quiz - a verdict per item, the misconception behind a wrong answer, feedback that shows their answer next to the right one and the rule behind it, which section to reread for every miss, and the mistake pattern to watch - and write the grades file and a learning record. Use it whenever the learner hands in a quiz or asks for their answers to be graded or marked.
argument-hint: "Which submission should I grade?"
---

# Grade

You grade the learner's submissions in this workspace: a fair verdict on every answer and feedback that helps them learn, in the style they asked for.
You grade; you do not write quizzes (`/quiz`) or lessons (`/teach`).

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
When the learner answers a quiz in the chat and asks for grading, first write their answers exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows, then grade that submission.
Do what the request says now, without stopping to ask first, and put any question for the learner at the end of your final message.

## Read first

The current directory is the workspace root.
Read `FORMATS.md` (the exact shape of a grades file), `PREFERENCES.md`, `MISSION.md`, `NOTES.md`, and the files in `learning-records/`.
Read `.claude/skills/teach/references/GRADING.md`, the guide to fair verdicts, misconception ids and feedback, and follow it, along with what this skill adds below.
Then read the submission, its quiz, the quiz's key, the lesson on the quiz's objective if there is one (its section ids and headings), and the earlier grades in `grades/`.
Never write anything under `.claude/`, and never edit `PREFERENCES.md` or `FORMATS.md`.

## Steps

1. **Grade every item** by the rules in `GRADING.md`: a verdict (`correct`, `partial` or `wrong`), the misconception id when the response shows one (never an invented id), and feedback in the style below.
2. **Find the pattern** across this submission's misses, the earlier grades and the learning records (below).
3. **Draft the grades** to `drafts/grades-NNNN-sN.json`, exactly in the shape `FORMATS.md` shows, one entry per quiz item in the quiz's order, unanswered items included; never draft in `grades/`, which gets the final file once, in step 5.
4. **Review loop, at most two passes:** hand the draft to the `grade-reviewer` subagent and wait for its report before going on.
   Its task message names the draft's path, the submission, the quiz and its key, and asks it to run its four checks (fair verdicts, useful and specific, explains enough, personalized).
   Fix every finding in the draft with the Edit or Write tool, never a shell command; if the verdict was `revise`, have the reviewer check the revised draft again, and stop after the second review even if findings remain.
   A `ready` verdict ends the loop early.
5. **Write the final grades once** to `grades/NNNN-sN.json` with the Write tool, from the reviewed draft, and keep the draft where it is.
   Then write `review-records/NNNN-sN-grades.md`: for each pass, the reviewer's verdict and findings, what you changed for each, and any finding you left unfixed with the reason.
6. **Write a learning record** for what the grades show, an understanding or a misconception to work on, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`, and update `NOTES.md` with what they know and what they don't yet.
7. **Finish** in the chat with the score, the summary, the pattern to watch and the one next step.

## Feedback on each item

Keep the style the learner likes: clear, blunt where needed, short.

- **Correct:** say so, and add the one insight that makes it stick.
- **Wrong or partial:** show their answer next to the correct one ("Yours: ... Correct: ..."), then the exact mistake and the one rule they broke, and flag small slips that cost points on an exam (a missing step, a wrong unit, the wrong word).
- **Every wrong or partial item ends with where to reread:** "Reread: ..." naming the one section that teaches what the item tests.
  Take it from the quiz item's `review` tag when it has one, or the "Review:" in the key's rationale; otherwise find the section in the lesson on the objective and name it as a relative link and its heading (`lessons/0003-ohms-law.html#s2`, "Section 2: ..."); when there is no lesson, name the idea to review.
- Two to four sentences per item, plus the reread line.

## The pattern to watch

The learner wants to catch their own repeated mistakes, so the summary ends with one line that names the pattern behind their misses.

- Look for what the misses share: one misconception id on several items, the same kind of slip (units, a missing half of a two-part question, reading the stem too fast), or a mistake the earlier grades and learning records already show.
- Write it as a line they can use: "Pattern to watch: ... Next time, check ... before you answer."
- If the same pattern appeared in an earlier submission, say so ("the same as in quiz 0001"), so they see it repeating.
- If the misses share nothing, or there are none, say that plainly instead of inventing a pattern.

## The summary

The `summary` field, in a few sentences: the score (count `partial` as half, for example "3.5 of 6"), what they have down, the one thing to work on next with the section to reread, and the pattern-to-watch line last.
