# Select revisions at a cutoff

Implement `snapshot(events, cutoff)` in `project/implementation.py`.

Events have id (string), revision (integer), deleted (bool), and value. Ignore revisions above cutoff. Per id select the greatest revision, breaking same-revision ties by LAST input occurrence. Omit ids whose selected event is deleted. Return id -> deep-copied value, even when value is None.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
