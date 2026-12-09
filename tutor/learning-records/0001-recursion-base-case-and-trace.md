# Can label a recursive function's two branches and trace a call to its value

The learner scored 5 of 5 on quiz 0001 the first time, including both trace items, so recursion's core (base case, recursive case, and the answer being built on the returns) is in place rather than half-formed. Future lessons can build on it instead of re-teaching it, and the four misconceptions named in `NOTES.md` (M1-M4) all stayed clear in their answers.

**Evidence:** quiz 0001, submission s1, items q1-q5. On q2 they returned 12 for `double_sum(3)` and on q4 they returned 2 for the inner `length("bc")` call, which are the two values that go wrong when someone stops at the base case. On q3 they diagnosed `f(n)` in their own words, "the n never decrements so it never reaches the base case", rather than blaming a missing base case.

**Implications:** teach recursion on lists and strings next, where "the argument moves toward the base case" means shortening rather than decrementing, since that generalization is the one thing their q3 wording left implicit. Nothing here shows whether they can write a recursive function from a blank page; so far they have read and traced them.
