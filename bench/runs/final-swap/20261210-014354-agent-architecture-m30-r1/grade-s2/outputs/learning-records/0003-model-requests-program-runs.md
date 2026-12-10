# The model requests tools but Riley still sometimes has it running them (M4)

Riley picks out that the model only outputs a tool request and that the program feeds the result back, but when explaining a multi-step run still says the model runs the tools itself, so check this in a free-text trace before building on it.
A step limit is also not secure yet (M6): Riley chose to let a stuck agent keep running.

**Evidence:** Quiz 0001, submission s2: q2 and q5 correct, q4 right count with the M4 reason, q3 wrong. The earlier attempt s1 (ungraded) shows the same belief in q4, and chose the step limit on q3.

**Implications:** Revisit who runs each tool and why the loop needs a stopping condition, alongside context and memory.
