# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

The one skill that made the biggest difference was the new tutor skill on round 6. The replies went from about 200 words to roughly 85 and 113. The cost also fell from 0.64M to 0.52M tokens which is the only job that got cheaper. However, the tutor score didn't move and stayed at 0.5. 

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The lesson loop earned its expensive cost of 1.13M extra tokens because it fixed facts which were wrong in the quick run and terms that were used before being defined.

The grade loop got 0.58M tokens more expensive and didn't catch any wrong verdicts so it was not worth the extra cost just for that minimal improvement.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

The lesson didn't get better by my own ratings: they were already high and stayed exactly the same, 5/4/5/4 in both c2-review and c3-split. Splitting the teach job raised the lesson's tokens by about 44%, from 2.22M to 3.20M. Personally I wouldn't pay that price again because the lessons are just about the same but cost more now.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

The final didn't drop any components and kept all four skills and 6 subagents. The rule I used to decide was if it was slightly helpful then the cost didn't matter as long as the learner benefitted. I expected better lessons and lower cost but I rated the lessons about the same while the lesson tokens rose 44%. I still kept it though because my initial ratings were biased and they were slightly better but not enough to warrant a whole number change. These are still kept because the grade reviewer still benefitted the learner and the personalized feedback is nice. 

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I removed the grade reviewer and I predict that the grading will get cheaper without the reviewer because adding costed me about .58M more per run. I imagine the verdict agreement to be the same but the feedback to get worse since its not double checking them.

Grade tokens: 1.76M in final (2 runs) against 0.70M in the ablation (1 run)

The run lets me claim of the verdict agreement / false-wrong / misconception hits: 1.00 / 0.00 / 1.00 in both. However it can't show whether the 0.70M usage holds every time or if the feedback got worse.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

Teach 1-1
Quiz baseline 2-0
Grade final,baseline, tie 14-9-1
Tutor final 12-0

The tallies above agreed on teach, grade, and tutor. But disagreed on quiz. The tutor being personalized was a huge improvement but it was barely blind I can definitely tell because of the length and specific problem. The quiz was more thorough which is why I preferred the baseline option.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

The final was behind on the shared topic because it was 0.83 against 1.00 score but tied on the test topic with 1.00 each. The length of the final was closer to the asked length at 0.82 compared to the baseline's 0.57. However the final cost 3.5 times against the baseline on the test topic so I would say the final did beat the baseline but the gain is minimal for the cost required for it. On my test topic, final's gain over the baseline was greater than on the shared topic, because on facts it went from 0.83 on the shared topic to 1.00 on the test topic, but on length it was 1.15 to 0.82.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

I agreed with 7 of the 10 verdicts. One that I especially disagreed with was a verdict where the judge believed that the reply helped the user too much and hinted towards an answer. I didn't see this knowing the answer so a person who is not as knowledgable wouldn't be able to use the hints or believe them to be too obvious.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

I tried a personalization swap run where I changed the preferences of the tutor to one that is short, concise, and looked at the big picture first. Even though the lesson went from 5409 to 3357 words, the quality still held as the facts went up, agreements stayed the same at 1 and the behavior range was above the final run going from 0.33-0.50 to 0.67. The run can't be decisively better in general because the length ratio is at the bare minimum and its 1 run against two final runs. 
