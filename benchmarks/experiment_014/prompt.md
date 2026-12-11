# Discover delay units and fractional rounding

Implement `adapt(value)` in `project/implementation.py`.

value is a nonnegative decimal string below 10^9 with at most six fractional digits. Return integer delay milliseconds. The provider interprets the input as seconds or milliseconds, then rounds a fractional millisecond by floor or ceiling.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
