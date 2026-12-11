# Discover natural sorting and case behavior

Implement `adapt(value)` in `project/implementation.py`.

value is a list of nonempty ASCII alphanumeric strings. Return a stable sorted copy preserving original strings. Comparison is either ordinary lexical order or token order: split runs of ASCII digits, compare numeric tokens by integer value and nondigit tokens lexically; nondigit tokens sort before digit tokens. Before comparison, either preserve case or casefold. Equal keys keep input order.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
