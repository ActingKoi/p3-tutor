# The model only requests a tool call; the program runs it, but the old belief resurfaces

On the second attempt at quiz 0001, Riley correctly says the model outputs a request naming the tool and its arguments (q2) and that the result goes back as the next input (q5). Riley still writes that "the model runs one tool itself each time" (M4) in the q4 reasoning, and chose "it will eventually fix the bug" on q3 (M6, no stopping condition), which was right in the first attempt.

**Evidence:** quiz 0001, submissions s1 and s2, items q2, q3, q4, q5, q6.

**Implications:** Next lessons should state who acts at each step (model writes a request, program runs it) and why a loop needs a stopping condition, before moving to context and memory. Tool choice from the full description, not only the name (q6), is still partial.
