# Discover minor-unit scale and tie behavior

Implement `adapt(value)` in `project/implementation.py`.

value is a signed finite decimal string below magnitude 10^9 with up to six fractional digits. Return integer minor units. The scale is either 100 or 1000; ties at a minor-unit boundary round half-even or half-away-from-zero. Use exact decimal arithmetic.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
