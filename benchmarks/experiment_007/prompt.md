# Discover invoice rounding stage and ties

Implement `adapt(value)` in `project/implementation.py`.

value is a list of finite decimal strings, each magnitude below 10^9 and at most six decimal places. Return their invoice sum as a two-place string with rounded zero normalized to 0.00. The provider either rounds each line to cents before summing or rounds only the total; cent ties use either half-even or half-away-from-zero.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
