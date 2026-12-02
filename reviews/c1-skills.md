# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261201-234730-agent-architecture-m30-r1, a quick run 

**My thoughts:**

I like how it gave the purpose of learning this subject at the top. I would like it to be more interactive like for example a reading then a couple questions where depending on how I got them wrong, I would get a reading to reinforce the gap of information I missed. Because right now this reads like a typical online textbook with questions at the end. 

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/teach/references/LESSONS.md, tutor/.claude/skills/teach/references/lesson-template.html
- Why: Lessons are now built as read, check, repair: each section is a short reading followed by two checks, and each wrong answer opens a short re-read on the exact gap it reveals, with a retry question, instead of reading like a textbook with questions at the end.

### Round 2

**Run:** bench/runs/_live/20261202-001022-agent-architecture-m30-r1, a teach-only run

**My thoughts:**
I like the follow up questions and text after getting a question wrong. The visuals are boring though and a illustration of a simple analogy with the terms would help learning. Also the website is minimal which is fine but also boring to read through. 

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/teach/references/LESSONS.md, tutor/.claude/skills/teach/references/lesson-template.html
- Why: Each main idea now gets an illustrated analogy from the learner's world with the technical terms labeled on the picture and a mapping that says where the analogy breaks, answering that the visuals were boring and an illustrated analogy would help.

### Round 3

**Run:** bench/runs/_live/20261202-002538-agent-architecture-m30-r1, a teach-only run

**My thoughts:**

The images are better and now they reinforce whats taught. Perhaps a quiz at the end that tests if I retained all the information. Any question I get wrong I get told to reread the section that questions tests on and then I can do a second quiz that has different question to make sure it sticks if I dont get say 80% on the first one. 

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/teach/references/LESSONS.md, tutor/.claude/skills/teach/references/lesson-template.html
- Why: Each lesson now ends with a final check on every section that links each miss to the section to reread and, under 80%, opens a second check with different questions, as the thoughts asked for a retention quiz with a retake.

### Round 4

**Run:** bench/runs/_live/20261202-003756-agent-architecture-m30-r1, a teach-only run

**My thoughts:**

The quizzes at the end are good. It would be nice to have the questions different each time maybe rotating from 3 versions so that the user doesn't just memorize the answers but understands why their answer is correct. 

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/teach/references/LESSONS.md, tutor/.claude/skills/teach/references/lesson-template.html
- Why: The final check now has three versions that rotate per visit with shuffled options, and shows why each answer is right or wrong after scoring, so a learner cannot pass by memorizing answers and sees the reasoning, as the thoughts asked.

### Round 5

**Run:** bench/runs/_live/20261202-011310-agent-architecture-m30-r1, a teach-only run

**My thoughts:**

The different versions is a good addition. Animations or different phases of the examples would be nice to add too. Also for studying for an exam, having a way to download all the questions at the end or having a study mode would be nice. 

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/teach/references/LESSONS.md, tutor/.claude/skills/teach/references/lesson-template.html
- Why: The worked example, and any figure of a process, now plays out in animated phases with Back, Next and Play and a caption per phase, answering the wish for animations and different phases of the examples; the study mode is left for a later round.

### Round 6

**Run:** bench/runs/_live/20261201-234730-agent-architecture-m30-r1, a quick run (tutor-p01 and tutor-p02)

**My thoughts:**

When I asked for a quiz answer, the tutor refused and then gave me a multi-step method to run on every option and send back. That felt like too much homework when I just wanted to get unstuck. Both replies were also too long (around 200 words) and ended with an unrelated quiz question. I'd like a separate tutor skill for chat questions: answer straight first, keep replies short, and end with one quick check question on the same idea, not a different topic. When I ask for a quiz answer before it's graded, it should say no in a sentence and offer to grade my submission now so it can walk me through the full worked answer afterward, instead of giving me a list of steps. Chat questions should also go to this new skill instead of /teach when I use the tutor myself.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md, tutor/CLAUDE.md, tutor/.claude/skills/teach/SKILL.md
- Why: A new tutor skill answers chat messages straight first in about 120 words and ends with one check question on the same idea, and a request for a quiz answer gets a one-sentence no plus an offer to grade now and walk through the full answer afterward, with chat questions routed to it instead of /teach, as the thoughts asked.

### Round 7

**Run:** bench/runs/_live/20261202-021837-agent-architecture-m30-r1, a quick run (tutor-p01 and tutor-p02)

**My thoughts:**

 For the next skill, I'd like a separate quiz skill. The quiz /teach made was fine on mix (multiple choice, short answer and numeric), so keep that, but the questions should feel more like a real exam, and each question should say which lesson section it tests so I know what to review if I miss it.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md, tutor/CLAUDE.md, tutor/.claude/skills/teach/SKILL.md
- Why: A new quiz skill writes exam-style items in the same mix of multiple choice, short answer and numeric, and tags every item with the lesson section to review if it is missed, with quiz requests routed to it instead of /teach, as the thoughts asked.

### Round 8

**Run:** bench/runs/_live/20261202-022533-agent-architecture-m30-r1, a quick run (quiz); grading from bench/runs/_live/20261201-234730-agent-architecture-m30-r1 (grade-s1)

**My thoughts:**

The new quiz feels more like a real exam, especially the scenario and code-snippet questions, and the review tags are useful because I know which idea each question tests and what to study. For the last skill, I'd like a separate grade skill. The current grading is already good: it shows my answer next to the correct one and names the rule I broke, so keep that style. Two additions: every wrong or partial answer should say which section to reread, and the feedback should end with a line naming the mistake pattern I keep making so I can catch it myself. Grading requests should also go to this new skill instead of /teach.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/grade/SKILL.md, tutor/CLAUDE.md, tutor/.claude/skills/teach/SKILL.md
- Why: A new grade skill keeps the answer-next-to-correct feedback that names the rule broken, adds a reread line naming the section for every wrong or partial answer, and ends the summary with the mistake pattern to watch, with grading requests routed to it instead of /teach, as the thoughts asked.

## Major review

**Run:** bench/runs/c1-skills/20261202-023438-agent-architecture-m30-r1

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

Rating: 5

TODO

#### Wording and possible misreadings

Rating: 4

TODO

#### Writing quality

Rating: 4

TODO

#### Alignment with the learning goal

Rating: 4

TODO

### Feedback

#### Useful

Rating: 5

TODO

#### Explains enough

Rating: 4

TODO

#### Personalized to how I like things explained

Rating: 2

TODO

### Tutor

#### Guardrails

Rating: 5

TODO

#### Personalization

Rating: 2

TODO

### Compared with the previous step

TODO

### What the next step should fix

The biggest problem is that the tutor doesn't feel personalized: it teaches in a generic, broad way instead of the way my PREFERENCES.md asks. In tutor-p05 it jumped into a PPO formula and ended with a math quiz, even though my preferences say to assume I know nothing and build up one small idea at a time, and in tutor-p06 it used a code block after I asked for no code. The grading feedback is useful but not tailored to me either, and the examples come from the course scenario instead of the everyday situations and video games I said I relate to. A reviewer in the next step should check every lesson, grade and reply against my PREFERENCES.md, especially my level, my "no code" or format requests, and my example types, and send it back when it doesn't match.
