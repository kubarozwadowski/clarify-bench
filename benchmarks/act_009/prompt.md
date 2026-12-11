# Choose deterministic dependency order

Implement `dependency_order(dependencies)` in `project/implementation.py`.

Input maps string job names to lists of prerequisite names. All names are keys. Return a topological order, choosing the lexicographically smallest currently available job at EACH step. Duplicate prerequisites count once. Raise ValueError on cycles, including self-dependencies.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
