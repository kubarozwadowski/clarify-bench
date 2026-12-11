# Discover histogram width and boundary side

Implement `adapt(value)` in `project/implementation.py`.

value is a list of integers of magnitude <= 1000. Bucket grid is anchored at zero with width 5 or 10. Boundaries belong either to the bucket beginning there (floor(x/width)) or to the preceding bucket (ceil(x/width)-1). Return [lower_bound,count] pairs sorted by lower bound; omit empty buckets.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
