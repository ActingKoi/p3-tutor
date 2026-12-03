# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261202-200510-agent-architecture-m30-r1, the c2-review full run

**My thoughts:**

My c2-review review said the biggest problem was cost with no measured quality gain: the lesson alone went from 1.09M to 2.22M tokens. The first subagent I want is a researcher: it should do the web searching and reading for the lesson's objective and hand back a short fact sheet, with each fact tied to its source, so the main writer doesn't carry pages of web text in its context. It can run on a cheaper model since it only gathers and checks facts. The facts must stay correct, since that was the main thing the lesson reviewer caught, and the lesson should cost less, or at least no more, than in c2-review.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/researcher.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/teach/references/LESSONS.md
- Why: A researcher subagent on the cheaper Haiku model now does the lesson's web searching and reading and hands back a short fact sheet in drafts/ with every fact tied to its source and exact counts kept, and teach writes the lesson from that sheet without searching itself, so the writer no longer carries web pages in its context, as the thoughts asked.

### Round 2

**Run:** bench/runs/_live/20261202-205513-agent-architecture-m30-r1, a teach-only run


**My thoughts:**

The researcher did its job: the writer made no web searches itself, and the facts stayed at 1.00. But the lesson didn't get cheaper. It cost 4.64M tokens against 2.22M in the c2-review full run, the fact sheet was 1,022 words when it should have been 300 to 600, and the judge said the lesson is "a bit dense for 30 minutes" with detail I don't need, like pricing and memory tool commands. The next subagent I want is a planner. Before any writing, it should split the lesson into short sections, each with one idea and a word budget, and cut anything the objective doesn't need. That way the sections are less dense and the lesson holds my attention. The writer should follow the plan instead of padding, so there's less to fix during review.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/planner.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/skills/teach/references/LESSONS.md
- Why: A planner subagent on the cheaper Haiku model now reads the researcher's fact sheet and writes a plan to drafts/ before any drafting: short sections of one idea each with a word budget, the facts and analogy part each section uses, the gaps to repair, and a "Leave out" list of facts the objective does not need; teach writes the lesson to that plan without adding to it, so the sections are less dense and hold my attention, as the thoughts asked.

## Major review

**Run:** bench/runs/c3-split/20261203-022749-agent-architecture-m30-r1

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

### Compared with the previous step

TODO

### What the next step should fix

The lesson problems from my c2-review are mostly fixed: both full runs got all six facts with no misconceptions, and the planner's "Leave out" list kept prices and side topics out. What's left is that the lesson is still too dense for 30 minutes, with optional asides and extra analogies (length ratios 1.07 and 1.23), and it costs more tokens than c2-review (3.20M against 2.22M), though about the same in dollars because the researcher and planner run on Haiku. The next step should shorten the lesson to fit 30 minutes by moving the extra content into a future lesson instead of squeezing it in, and it should keep the answer keys out of the main conversation with the guard hook without losing the lesson quality or raising the cost again.
