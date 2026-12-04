# The program runs the tools and ends the loop; Riley still slips on both

On quiz 0001 (s2, spaced practice) Riley correctly said the model only writes a tool request (q2) and that a tool result goes back in as the next input (q5), but still wrote that the model runs the tools itself (M4, q4 reasoning) and expected a stuck loop to eventually succeed with no step limit (M6, q3).
Next lessons should make the split explicit: the model requests, the program runs, and the program owns the stop condition. Tool descriptions (how the model picks a tool) also need a refresher, since q6 was answered "by the name".

**Evidence:** quiz 0001, submission s2, items q2, q3, q4, q5, q6; M4 also appeared in s1.
