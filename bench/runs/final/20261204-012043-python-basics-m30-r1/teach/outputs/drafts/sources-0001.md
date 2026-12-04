# Fact sheet: O2, store, look up, update and loop over a Python dict

## Sources
- [S1] "Data Structures", section 5.5 "Dictionaries", Python 3 tutorial, Python Software Foundation - https://docs.python.org/3/tutorial/datastructures.html (primary)
- [S2] "Built-in Types", "Mapping Types — dict" and "Dictionary view objects", Python 3 standard library reference, Python Software Foundation - https://docs.python.org/3/library/stdtypes.html
- [S3] "Python Help" category, Discussions on Python.org (community forum) - https://discuss.python.org/

## Core facts
- A dict is a set of key: value pairs whose keys are unique within one dictionary; `{}` is an empty dict, and a comma-separated list of key: value pairs inside braces creates a filled one. [S1]
- `d[key]` returns the value stored for that key, and raises a KeyError if the key is not in the dictionary. [S1][S2]
- `d.get(key)` returns None for a missing key, and `d.get(key, default)` returns the default instead; with a default given it never raises KeyError. [S1][S2]
- `key in d` tests whether a single key is in the dictionary; `key not in d` is the negation. [S1]
- `d[key] = value` sets the value for that key. The reference lists this operation without any KeyError note. [S2]
- `del d[key]` removes that key:value pair and raises a KeyError if the key is not present. [S2]
- `d.pop(key)` removes the key and returns its value; `d.pop(key, default)` returns the default if the key is missing, and without a default a missing key raises KeyError. [S2]
- `len(d)` returns the number of items (key-value pairs) in the dictionary. [S2]
- `iter(d)` returns an iterator over the keys, so `for k in d` loops over keys. [S2]
- `d.items()` gives (key, value) pairs, and `for k, v in d.items()` gives both at once. [S1]
- `d.keys()` and `d.values()` return view objects, and a view reflects later changes to the dictionary. [S2]
- `list(d)` returns the keys in insertion order; `sorted(d)` returns them sorted. [S1]
- Dictionaries preserve insertion order, and updating an existing key does not move it. [S2]
- Keys must be immutable: strings and numbers can always be keys, tuples can be keys only if they contain only strings, numbers or tuples, and lists cannot be keys. [S1]

## Common wrong ideas
- A list can be a dict key because it is a sequence - Lists are mutable, so they cannot be keys; a tuple of strings or numbers can. [S1]
- Looking up a missing key returns None - `d[key]` raises KeyError; only `d.get(key)` returns None. [S1][S2]
- `in` checks the values - `in` checks keys only. [S1]
- `for x in d` gives you the values - it gives the keys; use `d.values()` or `d.items()` for values. [S2]
- Dictionaries are sorted by key - they keep insertion order (guaranteed from Python 3.7). [S2]
- You can add or delete keys while looping over the dict safely - the docs warn that this may raise RuntimeError or fail to visit all entries. [S2]
- `get` adds the key when it is missing - the reference describes `get` only as returning the value or the default, and it does not change the dict. [S2]

## Exact wording to keep
- Key rule: "strings and numbers can always be keys" and tuples "if they contain only strings, numbers, or tuples". [S1]
- Lookup error: "Raises a KeyError if key is not in the map." [S2]
- get: "Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError." [S2]
- Insertion order: "Changed in version 3.7: Dictionary order is guaranteed to be insertion order." [S2]
- The three view methods are named exactly keys(), values(), items(). [S2]
- Looping over both halves: `for k, v in knights.items():` [S1]

## Not covered by the sources
- The counting pattern (`d[w] = d.get(w, 0) + 1`) is not shown in any source I opened; it follows from the get and assignment facts above, but no source demonstrates it.
- Whether dict values may be any type: the pages read only restrict keys, not values.
- A worked example with a game inventory or high-score table: none of the sources uses one.
- r/learnpython: Reddit could not be fetched from this environment, so no r/learnpython page was opened; S3 is the community source used instead.
