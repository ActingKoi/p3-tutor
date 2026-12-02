# Riley knows the model only requests tools, but still slips into "the model runs them"

On the second attempt at quiz 0001 (spaced practice), Riley correctly said the model outputs a tool request (q2) and that the result goes back as the next input (q5), fixing the first attempt's M4 on q2. The reasoning on q4 still said the model runs the tools itself, though the count (4) was right, and q3 showed M6 (an agent needs no stopping condition), which the first attempt had right.

**Evidence:** quiz 0001, submission s2, items q2, q3, q4; compared with s1.

**Implications:** Before building on context and memory, revisit who runs a tool (the program) with one traced example, and recheck the stopping condition. Tool descriptions as the basis for tool choice (q6) are shaky: s1 had it, s2 said only "by the name".
