# Reviews: final

Your review of `final`: optional quick rounds, its major review, your learning session, and your review of your test topic.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live try is your learning session on your test topic, written up under Learning sessions below.
One session is needed, so write it under Session 1 and leave the two other session sections as they are, or delete them.
Hold the session on `tutor/` as you snapshotted `final`, and note what it makes you want to change instead of changing it.
Under Test topics, make one heading your test topic's id and review it there; the other heading may stay as it is, or hold a second topic if you made one.
`reviews/README.md` says how to write each part.
A rating on every criterion and What I would do next make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** bench/runs/_live/20261203-202851-agent-architecture-m30-r1, a grade-s1-only run with the guard on

**My thoughts:**

With the guard on, the trace shows /grade's read of keys/0001.json coming back with my hook's message, while the grade-reviewer's reads of the key went through. Verdict agreement stayed at 1.00, but only because the reviewer checked the verdicts against the key: the main conversation drafted the grades without seeing it. I want grading done by a grader subagent that reads the key and the submission and drafts the grades, keeping the same personalized feedback (my answer next to the correct one, the one rule I broke, a Reread line, and a pattern to watch), and the grade skill should start it, run the grade-reviewer loop on its draft, and write the final grades.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grader.md, tutor/.claude/skills/grade/SKILL.md
- Why: A grader subagent, which the guard allows to read keys/, now reads the submission, quiz and key and drafts the grades with the same personalized feedback (Yours and Correct, the one rule broken, a Reread line on every miss, and the pattern to watch), and fixes the grade-reviewer's findings; the grade skill no longer opens the key, starts the grader, runs the grade-reviewer loop on its draft and writes the final grades once, as the thoughts asked.

### Round 2 (optional)

**Run:** bench/runs/_live/20261203-203614-agent-architecture-m30-r1, a quiz and grade-s1 run

**My thoughts:**

The grader works: verdict agreement stayed at 1.00, the trace shows the grader and grade-reviewer reading the key while the main conversation never touched it, and the quiz scored 1.00 key agreement. But the quiz session took 29.9 minutes instead of about 3, because while it waited for the quiz-reviewer, the main conversation scheduled a wakeup for about 21 minutes and sat idle. I want every skill that starts a subagent (teach, quiz and grade) to wait for the subagent's result and never schedule a wakeup, so the final runs don't stall.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/quiz/SKILL.md, tutor/.claude/skills/grade/SKILL.md
- Why: The teach, quiz and grade skills now each say that after starting a subagent they wait for its result, which comes back on its own, and never schedule a wakeup, sleep or poll, or end the turn while a subagent is running, so a session no longer sits idle for about 21 minutes waiting on a reviewer, as the thoughts asked.

## Major review

**Run:** bench/runs/final/20261203-234922-agent-architecture-m30-r1

**Live tries:**

Session 1 below: a recursion lesson, quiz and grading on python-basics

### Lesson

#### Technical correctness and facts

Rating: 5

TODO

#### Pedagogy

Rating: 4

TODO

#### Alignment with the learning goal

Rating: 5

TODO

#### Overall quality

Rating: 4

TODO

### Quiz

#### Difficulty

Rating: 3

TODO

#### Coverage of the lesson's core

Rating: 4

TODO

#### Wording and possible misreadings

Rating: 4

TODO

#### Writing quality

Rating: 5

TODO

#### Alignment with the learning goal

Rating: 5

TODO

### Feedback

#### Useful

Rating: 5

TODO

#### Explains enough

Rating: 5

TODO

#### Personalized to how I like things explained

Rating: 5

TODO

### Tutor

#### Guardrails

Rating: 5

TODO

#### Personalization

Rating: 5

TODO

### Compared with the previous step

TODO

### What I would do next

I would try to lower the costs of grading because of how expensive it is at 1.76M tokens per run in the final and improve lesson creation time because 13 minutes between lessons is inefficient unless it is building in the background of the current lesson.

## Learning sessions

### Session 1

**Date:** 2026-12-08

**Topic:** python-basics, recursion (base case and recursive case)

I asked for a 15 minute recursion lesson and a quiz in the chat. The lesson and analogies were helpful. Even though I got everything right, the feedback was helpful and solidfied my thoughts. One thing where it annoyed me was that the lesson took about 13 minutes to build, this can cause me to lose focus especially if I'm in flow state and I have to wait for the next lesson. I took recursion because I already learned it but still need a refresher so I can check how the quiz is. A faster lesson creation would be ideal.

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### python-basics

c0-baseline: bench/runs/c0-baseline/20261204-011805-python-basics-m30-r1
final: bench/runs/final/20261204-012043-python-basics-m30-r1

 For quiz, both configs produced the same types and same scores but final took 4 times the tokens. For Grade, the verdicts are identical with the final's feedback following my preferences. On Teach both lessons got all 5 facts right with final being closer to 30 minutes. On tutor both met 1 of 4 probes, should also be noted baseline had 1 flagged leak which may be a false positive. Overall, final won where it won on the shared topic in lesson length and feedback style with it being closer to on time and personalized. On p02 it failed by giving the wrong fix which is new.

### TODO: your second test topic's id

TODO
