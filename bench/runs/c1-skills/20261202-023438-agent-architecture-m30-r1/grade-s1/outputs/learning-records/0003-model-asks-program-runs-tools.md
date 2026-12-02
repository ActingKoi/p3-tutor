# Open misconception: the model runs the tools itself (M4)

On quiz 0001 (submission s1) Riley chose "the model opens the booking system" for q2 and counted one model call for a three-tool run in q4, so Riley still treats the model as running the tools. Riley also added automatic memory across sessions to q6 (M3). Riley does know the loop, the need for a step limit, and that tools are chosen from their descriptions.

**Evidence:** quiz 0001, submission s1, items q2, q4 (M4), q6 (M3); q1 and q3 correct.

**Implications:** The next lesson on context and memory should start by showing that each model call sees only the text the program sends, with a line-by-line trace of one request. The trace should mark who acts at each step (the model writes a request, the program runs the tool) and count the model calls. It should also show that memory between sessions has to be built and is not automatic. Check again with submission s2.
