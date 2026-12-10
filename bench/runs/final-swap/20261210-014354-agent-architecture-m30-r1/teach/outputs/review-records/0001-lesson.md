# Review record: lesson 0001 (O3, context and memory)

## Pass 1: verdict `revise`

| Finding | Change |
|---|---|
| Repairs and wrong-answer lines gave away the answer | Wrong-answer lines cut to short pointers; repairs shortened. |
| s2 and s3 stacked too many ideas | Caching moved under its own subheading; long-prompt pricing removed; s3 now states the problem, then the fix. |
| "Compaction" used before defined | Defined first; clearing described as a light form of it. |
| Unexplained terms (tool definitions, thinking, stop reason, handler, baseline, score) | Glossed or removed. |
| Embedding and `usage` field not explained | Both explained. |
| Prose too dense | s1 and s3 turned into bullets. |
| Path security got too much weight | One bullet; the second s4 check, its repair and a final item now cover what to save and where. |
| s1, s2, s3 weakly tied to the mission | Added a sentence to each. |
| Analogy break implied the model learned nothing | Reworded. |
| Cache read price stated as always 0.1x | Now "a small fraction, depends on the model"; retry no longer relies on a number. |
| Cached tokens and `usage` | Added that they are reported separately and count. |
| Official records missing from TL;DR, win and table | Added. |
| "Who decides what a memory file may touch" wording | Item replaced. |

## Pass 2: verdict `revise` (last pass)

| Finding | Change |
|---|---|
| Official records missing from the big picture | Added a staff register to the figure and map. |
| "Cache" never explained | Explained. |
| Path rule had no reason | Reason added. |
| "Locked drawer" suggested the official record | Renamed to notes drawer. |
| "Your program must build the smaller request" too absolute | Now allows an API feature. |
| "Student's history comes from notes" confusing | Now "preferences and unfinished requests". |

No findings left unfixed. The pass 2 fixes were not re-reviewed (two-pass limit).

## Departures from the plan or guide

- Repairs are shorter than the guide's 60 to 120 words, following the learner's request for brevity.
- After a miss the page shows no corrected answer, following `PREFERENCES.md`.
- Quiz 0002 was not sent to a reviewer. Its key has no `distractors` map: no misconception ids are recorded in the learner's files.
