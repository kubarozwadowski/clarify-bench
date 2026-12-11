# Discover signed range stop convention

Implement `adapt(value)` in `project/implementation.py`.

value contains integer start, stop, step; step is nonzero and abs(start), abs(stop) <= 100. Return an arithmetic sequence starting at start. For positive step it moves upward; for negative step it moves downward. The stop boundary is either inclusive or exclusive. A step pointing away from stop yields an empty list.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
