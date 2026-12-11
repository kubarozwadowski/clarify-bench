# Discover both interval endpoints

Implement `adapt(value)` in `project/implementation.py`.

value contains integer start <= end and records [{id: string, at: integer}]. Return ids of records in the window, preserving input order. Each endpoint independently may be open (excluded) or closed (included). Do not sort or deduplicate records.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
