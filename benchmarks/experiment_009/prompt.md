# Discover signed timestamp scaling

Implement `adapt(value)` in `project/implementation.py`.

value is a UTC ISO string ending in Z, years 1960..2100, optionally with up to six fractional-second digits. Return an integer relative to the Unix epoch. Units are either seconds or milliseconds; any fractional output unit is either floored toward negative infinity or truncated toward zero.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
