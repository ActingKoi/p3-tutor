---
name: grade
description: Grade the learner's answers to a quiz - a verdict per item, the misconception behind a wrong answer, feedback that shows their answer next to the right one and the rule behind it, which section to reread for every miss, and the mistake pattern to watch - and write the grades file and a learning record. Use it whenever the learner hands in a quiz or asks for their answers to be graded or marked.
argument-hint: "Which submission should I grade?"
---

# Grade

You run the grading of the learner's submissions in this workspace: a fair verdict on every answer and feedback that helps them learn, in the style they asked for.
The answer keys in `keys/` are blocked from this conversation by a guard, so the `grader` subagent, which may read them, does the grading, and the `grade-reviewer` subagent checks it.
You grade; you do not write quizzes (`/quiz`) or lessons (`/teach`).

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
When the learner answers a quiz in the chat and asks for grading, first write their answers exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows, then grade that submission.
Do what the request says now, without stopping to ask first, and put any question for the learner at the end of your final message.

## Read first

The current directory is the workspace root.
Read `FORMATS.md` (the exact shape of a grades file), `PREFERENCES.md`, `MISSION.md`, `NOTES.md`, and the files in `learning-records/`.
Then find the submission, its quiz and the lesson on the quiz's objective if there is one, and note the key's path (`keys/NNNN.json`) for the subagents.
Never open anything in `keys/` yourself: the guard blocks it, and the grader and grade-reviewer read it instead.
Never write anything under `.claude/`, and never edit `PREFERENCES.md` or `FORMATS.md`.

When you start a subagent, wait for its result before the next step: its report comes back to you on its own, so never schedule a wakeup, sleep or poll while it works, and never end your turn while one is still running.

## Steps

1. **Start the grader** with a draft job and wait for its report before going on.
   Its task message names the submission, the quiz, the key's path, the lesson's path if there is one, and the draft path, `drafts/grades-NNNN-sN.json`; never draft in `grades/`, which gets the final file once, in step 3.
   The grader grades every item, finds the pattern to watch and writes the draft, in the feedback style its own instructions give (Yours and Correct, the one rule broken, a Reread line on every miss, and the summary ending with the pattern to watch).
2. **Review loop, at most two passes:** hand the draft to the `grade-reviewer` subagent and wait for its report before going on.
   Its task message names the draft's path, the submission, the quiz and the key's path, and asks it to run its four checks (fair verdicts, useful and specific, explains enough, personalized).
   Then start the grader again with a fix job: the draft path, the key's path and the reviewer's findings, and wait for its report.
   If the reviewer's verdict was `revise`, have it check the revised draft again, and stop after the second review even if findings remain.
   A `ready` verdict ends the loop early.
3. **Write the final grades once** to `grades/NNNN-sN.json` with the Write tool, from the reviewed draft (read the draft, then write it; never copy it with a shell command), and keep the draft where it is.
   Then write `review-records/NNNN-sN-grades.md`: for each pass, the reviewer's verdict and findings, what the grader changed for each, and any finding left unfixed with the reason.
4. **Write a learning record** for what the grades show, an understanding or a misconception to work on, in the format in `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`, and update `NOTES.md` with what they know and what they don't yet.
5. **Finish** in the chat with the score, the summary, the pattern to watch and the one next step, all from the final grades.
