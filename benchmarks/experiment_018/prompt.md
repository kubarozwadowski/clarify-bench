# Discover percentile interpolation

Implement `adapt(value)` in `project/implementation.py`.

value contains numbers (list of finite integers of magnitude <= 10^6) and percentile (integer 0..100). Return None for an empty list. Otherwise sort values and use either nearest-rank (index max(0, ceil(p*n)-1)) or linear interpolation at index p*(n-1), where p is percentile/100. Return a number without extra rounding.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
