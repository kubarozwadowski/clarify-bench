# Apply patches atomically

Implement `apply_patch(record, patch)` in `project/implementation.py`.

Patch keys must already exist in record. If any key is unknown, raise ValueError before producing a result. Return a deep copy with supplied values replacing existing ones. None is an ordinary stored value, not deletion. Nested dicts are replaced, not merged.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
