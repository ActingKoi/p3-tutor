# Misconception to work on: the model runs the tools itself (M4), and remembers on its own (M3)

On quiz 0001 (submission s1), Riley believed the model opens the booking system and runs the tools itself, so counted 1 model call instead of 4, and also said the model remembers earlier sessions on its own.
Riley does understand the loop, the step limit as a stopping condition, and that the model picks tools from their names and descriptions.

**Evidence:** quiz 0001, submission s1, items q2, q4 (M4) and q6 (M3); q1, q3 correct.

**Implications:** Before context and memory, re-teach who does what: the model writes text, including tool requests, and the program runs tools and re-calls the model, one call per step. Memory between sessions is something the program saves and loads. Submission s2 is the spaced re-check.
