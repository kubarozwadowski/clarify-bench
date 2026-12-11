# Merge optional profile fields

Implement `merge_profile(current, incoming)` in `project/implementation.py`.

Return a deep copy of current updated by incoming top-level fields. Omitted keys retain their value; non-None values replace whole values. The unresolved product choice is whether incoming None clears a field or leaves it unchanged. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
