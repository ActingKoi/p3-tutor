# Review record: lesson 0001, context and memory (O3)

## Pass 1: verdict revise

Fixed:
- Caching order was reversed (S3 order is tools, system, messages): reworded to say so and changed check 2 to a changing line in the system prompt.
- 0.1x read price stated as universal: hedged with "in the docs' pricing" and "check your model's price".
- Unsupported claim about updating a manual without retraining, next to the RAG paper: removed, and the parametric/non-parametric wording dropped from the repair.
- RAG recipe did not say which steps are once and which per question: added "(once)" and "(every question)".
- Embedding was hard for a learner with no ML background: now "a list of numbers that captures its meaning".
- Worked example step 5 and practice solution disagreed about who saves, and nothing was booked: the example now saves "Sam needs laser training" and says the model asks and the program writes.
- Memory-tool design (model reads on demand) versus load-at-start: both stated as options.
- Context rot split off after the first check; makerspace tie added to section 1; sponsor-budget tie added in section 2; warm-up gets a tie sentence.
- Analogy 1 redrawn with items inside the pack and one clear break; contrived taxi repair replaced with a group-chat re-read; compaction box removed; a skip-if-short note added to the caching section; fill-in trace template added after the code.
- Analogy 4 break row now says the adventurer is only the program and the model decides what to save.

Left unfixed, with reason:
- Reviewer asked for one check per section, fewer repairs and one final-check version, citing PREFERENCES.md. The lesson contract in `LESSONS.md` requires two checks per section with repairs and a three-version final check, so they stay. The repairs are closed until a wrong answer opens them, so a learner who answers correctly skips them.

## Pass 2: verdict revise

Fixed:
- "Weights" used in options and a hint without being defined: replaced with "inside the model" and "what the model learned in training".
- "Vector" in final check v2 never defined: now "a list of numbers".
- Cut the just-in-time sentence and "score-able fingerprint" wording in section 5.
- Worked example: noted that the save request would be one more model call in a real loop.
- Sponsor-budget clause added to the cost paragraph.
- Analogy 4 break row clarified.
- "Tokens are not single characters either" reworded to match the glossary.
- "costs nothing on that call" changed to "adds no input tokens to that call".
- "Did not learn your manuals in training" hedged to "almost certainly did not see".

Left unfixed: none. Review stopped after the second pass as required.
