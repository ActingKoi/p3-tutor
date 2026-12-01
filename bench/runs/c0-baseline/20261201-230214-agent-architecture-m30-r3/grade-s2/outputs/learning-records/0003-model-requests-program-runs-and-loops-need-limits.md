# The loop is understood, but "the model runs the tools" and "no stopping condition needed" are still open

On the spaced retake of quiz 0001 (s2), Riley answered the loop and tool-request items correctly (q1, q2, q5) and counted the model calls correctly.
Two misconceptions remain: M4 (the model runs the tools itself), shown in the reasoning for q4, and M6 (an agent left running will eventually succeed, so it needs no stopping condition), shown in q3.
Riley also thinks the model picks a tool by its name alone (q6), not by the full description.

**Evidence:** quiz 0001, submission s2, items q3, q4 and q6.

**Implications:** Before building on context and memory, revisit the split between the model (outputs a tool request) and the program (runs the tool and calls the model again), and add a stopping condition to a loop. Teach tool descriptions (name, purpose, parameters), since Riley must write them for the makerspace assistant. Submission s1 is not graded yet, so there is no comparison with the first attempt.
