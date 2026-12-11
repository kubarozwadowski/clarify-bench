# Resolve user-facing label collisions

Implement `unique_name(existing, requested)` in `project/implementation.py`.

If requested does not collide, return it unchanged. Otherwise append " (2)", " (3)", etc. until free. Preserve requested spelling. Product must decide whether collision comparison is case-sensitive or casefolded. No whitespace normalization is allowed. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
