# Discover deduplication identity and winner

Implement `adapt(value)` in `project/implementation.py`.

value is a list of strings. Return one original string per identity, where identity uses either exact equality or str.casefold(). Retain either first occurrences in their original positions, or last occurrences in their original positions. Preserve relative order of the retained positions; do not sort.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
