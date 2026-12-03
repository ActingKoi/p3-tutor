# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Kept in final is yours, and with Kind it is all an entry needs.
Purpose and Review are yours too, and optional.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: The shipped lesson read like a typical online textbook with questions at the end, so I reshaped teach over five rounds into an interactive lesson: short readings with two checks each and a re-read for the exact gap a wrong answer shows, illustrated analogies with the terms labeled, worked examples that play out in phases, and a final check in three rotating versions that sends me back to the section I missed. It is a skill because it is one job done in one pass by the main agent.
- With and without: reviews/c1-skills.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: TODO

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: When /teach answered my questions in the chat, the replies were about 200 words, gave me a multi-step method to run on every option (too much homework), and ended with an unrelated quiz question. The tutor skill answers straight first, stays short, and ends with one check question on the same idea; when I ask for a quiz answer before grading, it says no in a sentence and offers to grade so it can walk me through the full worked answer afterward.
- With and without: reviews/c1-skills.md, Round 6 (without) and Round 7 (with)
- Review: TODO
- Kept in final: TODO

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: The quiz /teach made had a fine mix of question types, but I wanted it to feel more like a real exam and to tell me what to review when I miss a question. The quiz skill keeps the mix of multiple choice, short answer and numeric, writes scenario and code-based questions like an exam, and tags every question with the lesson section it tests.
- With and without: reviews/c1-skills.md, Round 7 (without) and Round 8 (with)
- Review: TODO
- Kept in final: TODO

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: The grading /teach did was already good, since it showed my answer next to the correct one and named the rule I broke, so the grade skill keeps that style and adds two things I wanted: a reread line pointing to the section for every wrong or partial answer, and a pattern-to-watch line at the end naming the mistake I keep making so I can catch it myself.
- With and without: reviews/c1-skills.md, Round 8 (without) and the c1-skills full run reviewed in its Major review (with)
- Review: TODO
- Kept in final: TODO

### lesson-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: TODO

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: TODO

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 3 (without) and Round 4 (with)
- Review: TODO
- Kept in final: TODO

### researcher

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: TODO

### planner

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 2 (without) and the c3-split full run reviewed in its Major review (with)
- Review: TODO
- Kept in final: TODO

### grader

- Kind: subagent
- Step added: final
- Purpose: TODO
- With and without: reviews/final.md, Round 1 (without) and the final full runs reviewed in its Major review (with)
- Review: TODO
- Kept in final: TODO
