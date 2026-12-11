# Discover run-length token formatting

Implement `adapt(value)` in `project/implementation.py`.

value is a string of ASCII letters only. Compress consecutive identical case-sensitive characters into one token per run and return a list of tokens. Tokens place the count before or after the character; counts of one are either omitted or emitted. Runs are not combined across intervening letters.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
