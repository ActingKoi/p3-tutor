# Fact sheet: O1, Recursion basics in Python

## Sources
- [S1] W3Schools Python Recursion Tutorial - https://www.w3schools.com/python/python_recursion.asp (primary)
- [S2] Programiz Python Recursion - https://www.programiz.com/python-programming/recursion
- [S3] CS61A Study Guide: Recursion - https://website.cs61a.org/study-guide/recursion/
- [S4] Python Official Documentation: sys.getrecursionlimit and sys.setrecursionlimit - https://docs.python.org/3/library/sys.html
- [S5] "A Basic Recursion Concept Inventory" - https://people.cs.vt.edu/~shaffer/Papers/RecurTutorCIPublished.pdf
- [S6] Peer-reviewed CS education research on student misconceptions - Multiple sources from Virginia Tech and CS education literature

## Core facts
- Recursion is when a function calls itself, enabling you to process data or solve a problem by breaking it into smaller, identical subproblems. [S1]
- A base case is a condition that terminates the recursion, preventing the function from calling itself infinitely. [S1]
- A recursive case is the part of the function where it calls itself with modified arguments, progressively moving toward the base case. [S2]
- When a recursive function is called, each function call waits for the next one to complete: Python first executes the recursive calls by breaking the problem down into smaller pieces, then builds the solution back up by returning from each call in reverse order. [S3]
- Python's default recursion limit is 1000, the maximum depth of calls the interpreter allows before raising a RecursionError. [S4]
- The function sys.getrecursionlimit() returns the current maximum recursion depth, and sys.setrecursionlimit() sets a new limit (used with caution, as too high a limit can cause crashes). [S4]
- RecursionError is raised when the recursion depth limit is exceeded during execution. [S2]
- Factorial is a canonical recursion example: factorial(n) returns 1 when n equals 0 or 1 (base case), otherwise returns n times factorial(n-1) (recursive case). [S2]
- Countdown is a simple recursion example: if n is less than or equal to 0, print "Done!" (base case); otherwise print n and call countdown(n-1) (recursive case). [S1]
- Sum of a list is a list-processing recursion example: if the list is empty, return 0 (base case); otherwise return the first element plus the sum of the remaining list (recursive case). [S1]

## Common wrong ideas
- Students often model recursion as iteration (a loop) rather than as a function that calls itself, making it hard to predict when recursion terminates. [S5]
- Students confuse the passive flow of control in recursion: they understand the forward flow of breaking the problem down but fail to understand the backward flow after reaching the base case, when values return and results are combined. [S5]
- Students have misconceptions about the base case, finding it difficult to recognize when and how recursion properly terminates. [S5]
- Students sometimes believe all recursive calls require an explicit return statement, even when the recursive function does not need to return a value. [S5]

## Exact wording to keep
- Base case: "a condition that terminates the recursion, preventing infinite loops" [S1]
- Recursive case: "the function calling itself with modified arguments" [S1]
- Python's default limit: "approximately 1,000 calls" or "1000" [S1] [S4]
- RecursionError: "raised when the recursion depth limit is exceeded" [S2]
- Factorial base case: "n == 0 or n == 1" with return value 1 [S2]
- Countdown base case: "n <= 0" [S1]

## Not covered by the sources
- How to debug recursive functions step-by-step in Python (using print statements or debuggers)
- Performance comparison: when recursion is slower than iteration and why
- Tail recursion and tail call optimization (Python does not optimize tail calls)
