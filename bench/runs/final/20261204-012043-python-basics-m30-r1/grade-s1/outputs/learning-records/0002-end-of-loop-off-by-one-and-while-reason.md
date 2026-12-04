# Off-by-one at the end of a loop, and "while is faster" (M5)

On quiz 0001 (3.5 of 6) Alex stopped tracing a while loop one pass early (q4: said 4, correct 5) and expected range(len(names)) to reach index 3 (q5, M1). They chose a while loop for the password game but gave speed as the reason (q6, M5) instead of an unknown number of repeats.
Next lessons should include traces that rewrite every pass, and teach for versus while by known count versus repeat until a condition. These are still open, not corrected.

**Evidence:** quiz 0001, submission s1, items q4, q5, q6; grades/0001-s1.json.

**Implications:** Use the per-pass trace table and the "party numbered 0 to 2" and "3 lives vs password" examples; recheck with a new quiz before treating them as fixed.
