# Discover normalization before message sizing

Implement `adapt(value)` in `project/implementation.py`.

value is a Unicode string. Return whether it fits a limit of 8 units. The provider either preserves text or NFC-normalizes it BEFORE counting, and counts either UTF-8 bytes or Unicode code points. No grapheme-cluster counting is used.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
