# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261202-023438-agent-architecture-m30-r1, the c1-skills full run

**My thoughts:**

My c1-skills review said the lesson felt generic and not personalized, so the first reviewer should be on the lesson. It should check the draft against my PREFERENCES.md: assume I know nothing, build up one small idea at a time, and tie each idea back to the problem the lesson is solving. The examples should be simple analogies from everyday situations or video games, and every fact has to be correct, since the c1-skills lesson said "two timings" and then listed three. When it finds a problem it should send the lesson back to be fixed, at most two times so it doesn't cost too much.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: A lesson-reviewer subagent now checks each draft lesson against PREFERENCES.md in four separate checks (knows-nothing build-up, tied to the problem, simple everyday or video-game analogies that are correct, and facts), and teach revises the draft and has it reviewed again at most twice before writing the final lesson, as the thoughts asked.

### Round 2

**Run:** bench/runs/_live/20261202-152842-agent-architecture-m30-r1, a teach-only run

**My thoughts:**

The reviewed lesson is less generic: the video game examples make it feel personalized to me. The extra cost is worth it, especially because the reviewer fixed facts that were wrong. Next I want a quiz reviewer. My c1-skills review gave quiz difficulty a 3, which is what I want, since the quiz shouldn't be too hard if I understood the lesson, so the reviewer should keep that level rather than make it harder. It should check that every question has one clear answer that can't be misread, that the options are the same length so none gives the answer away (q4 in an earlier quiz didn't), and that the quiz covers the lesson's main ideas and matches the learning goal. After that I want a grade reviewer, because grading should be personalized and give specific help based on what I missed.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: A quiz-reviewer subagent now takes each draft quiz from the stems alone and checks it in five separate checks (keeping the difficulty fair rather than harder, coverage of the lesson's main ideas, one clear answer per item, options of equal length, alignment with the goal), and the quiz skill revises the drafts and has them reviewed again at most twice before writing the final quiz and key, as the thoughts asked; the grade reviewer is left for Round 3.

### Round 3

**Run:** bench/runs/_live/20261202-194924-agent-architecture-m30-r1, a quiz-only run

**My thoughts:**

The quiz reviewer caught real problems: options of uneven length (q1, q3), review tags that gave away the answers, and a key that contradicted itself, so the extra cost was worth it. The last reviewer I want is on grading. My c1-skills review rated feedback personalization a 2, so the grade reviewer should check that every piece of feedback is written for me and my PREFERENCES.md, and gives specific help based on exactly what I missed, like the corrected version next to mine, the one rule I broke, and a short example I relate to, instead of a general explanation. It should also check that every verdict is fair and matches the key, and send the grades back to be fixed, at most two times.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: A grade-reviewer subagent now checks each draft of the grades in four separate checks (verdicts fair and matching the key, specific help on exactly what was missed with the corrected version and the one rule broken, enough explanation, and feedback personalized to PREFERENCES.md with an example I relate to), and the grade skill revises the draft and has it reviewed again at most twice before writing the final grades, as the thoughts asked.

## Major review

**Run:** bench/runs/c2-review/20261202-200510-agent-architecture-m30-r1

**Live tries:**

TODO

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

Rating: 5

TODO

#### Writing quality

Rating: 4

TODO

#### Alignment with the learning goal

Rating: 5

TODO

### Feedback

#### Useful

Rating: 4

TODO

#### Explains enough

Rating: 4

TODO

#### Personalized to how I like things explained

Rating: 4

TODO

### Compared with the previous step

TODO

### What the next step should fix

The problems from my c1-skills review are gone: the lesson, quiz and feedback are personalized now, with video game examples and feedback tied to the mistakes I actually made. The biggest problem is cost with no measured quality gain: total tokens went from 2.09M to 4.32M and the lesson alone from 1.09M to 2.22M, while every scorer check (facts 1.00, key agreement 1.00, verdict agreement 1.00) was already at its best in c1-skills. The next step splits the teach job, so it should bring the lesson's cost down, or at least not raise it again, and show a gain I can see, rather than adding more passes on top of the review loop.
