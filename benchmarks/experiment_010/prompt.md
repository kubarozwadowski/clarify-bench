# Discover Unicode key normalization

Implement `adapt(value)` in `project/implementation.py`.

value is a Unicode string. Return its normalized key. Provider normalization is either NFC or NFKC, followed by either str.lower() or str.casefold(). Preserve whitespace and punctuation.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
