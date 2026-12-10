# The model is still seen as running tools itself

Riley knows the loop is what makes an agent and that it needs a step limit, but answered as if the model opens the booking system and runs tools on its own (M4), and that it remembers tool choices across sessions (M3).
Fix who does what (model requests, program runs and saves) before teaching context and memory.

**Evidence:** quiz 0001, submission s1: q2 and q4 (M4), q6 (M3); q1 and q3 correct, q5 missing the reason.

**Implications:** Memory lessons should start from the point that nothing persists unless the program saves it and puts it in the model's input.
