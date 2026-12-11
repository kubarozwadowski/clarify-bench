# Discover search matching and case rules

Implement `adapt(value)` in `project/implementation.py`.

value has items (list of Unicode strings) and query (string). Return matching original strings in input order including duplicates. Matching is prefix or substring; comparison is either exact or str.casefold() on both sides. Empty query matches every item. No whitespace stripping or Unicode normalization.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
