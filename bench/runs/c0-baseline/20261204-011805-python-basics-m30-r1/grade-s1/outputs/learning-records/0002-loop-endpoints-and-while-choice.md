# Misconceptions to work on: range(n) includes n, and while is chosen for speed

On quiz 0001 (submission s1) Alex expected an IndexError at index 3 for range(len(names)) with three names (M1), stopped tracing a doubling while loop one pass early (answered 4, not 5), and chose a while loop for a password prompt because it is "faster" (M5).
They do understand that a while loop with an unchanged condition never ends (q3).

**Evidence:** quiz 0001, submission s1, items q3, q4, q5, q6.

**Implications:** Practice tracing with a table of variable values per pass, checking the condition after every pass. Teach the real reason for choosing while: the number of repeats is unknown.
