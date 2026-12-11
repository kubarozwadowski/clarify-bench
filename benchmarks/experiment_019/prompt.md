# Discover CSV quoting and line endings

Implement `adapt(value)` in `project/implementation.py`.

value is a list of rows of strings. Return comma-separated CSV using Python csv.writer behavior, double-quote escaping, and either QUOTE_MINIMAL or QUOTE_ALL. Record endings are either LF or CRLF, including after the final row. Empty row lists produce an empty string.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
