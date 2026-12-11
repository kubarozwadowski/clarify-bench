# Discover query pair ordering and escaping

Implement `adapt(value)` in `project/implementation.py`.

value is a list of [string key, string value] pairs, including repeated keys. Return a query string. The provider either preserves pair input order or stably sorts by key using Unicode code-point order, and encodes spaces as either + or %20. UTF-8 percent encoding uses uppercase hex and preserves only RFC 3986 unreserved characters. Pairs join with & and key/value with =.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
