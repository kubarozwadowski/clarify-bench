# Discover path escape configuration

Implement `adapt(value)` in `project/implementation.py`.

value is a Unicode path string. Return UTF-8 percent encoding with uppercase hex. Unreserved ASCII characters remain. The provider either preserves or escapes slash, and encodes spaces as + or %20. Literal plus must always be escaped; do not normalize path components.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
