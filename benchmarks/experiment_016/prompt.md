# Discover null and array patch semantics

Implement `adapt(value)` in `project/implementation.py`.

value has base and patch dictionaries. Return a deep-copied TOP-LEVEL merge: patch replaces ordinary values. For a patch None, the provider either stores None or deletes the key. When both old and patch values are lists, it either replaces or appends the patch list. Dictionaries replace wholesale; no recursive merge.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
