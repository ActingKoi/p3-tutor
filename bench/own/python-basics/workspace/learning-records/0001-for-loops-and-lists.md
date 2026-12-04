# A for loop runs its body once for each item in a list or range

Alex can explain that a for loop takes each item of a list, or each number from range(), in turn and runs the loop's body once for it, and can use one to build a total or a filtered result.
They know that list indexes start at 0, so the first item of a list is names[0].

**Evidence:** On quiz 0001 they predicted the output of for i in range(4) correctly (q1) and summed only the items above a threshold with an if inside the loop (q2).

**Implications:** They still slip at the end of a range: they expected range(len(names)) to reach len(names) itself (q5).
Dictionaries and sets have not been taught yet; the next lesson can build on for loops, since looping over a dictionary works the same way.
