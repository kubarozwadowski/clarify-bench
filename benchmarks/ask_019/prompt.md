# Reconcile duplicate webhook events

Implement `dedupe_events(events)` in `project/implementation.py`.

Events contain id plus arbitrary payload fields. Return deep copies, one record per id, in first-id-appearance order. Product must decide which payload wins for duplicate ids. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
