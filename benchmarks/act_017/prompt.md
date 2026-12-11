# Apply tombstones while folding updates

Implement `fold_updates(updates)` in `project/implementation.py`.

Each update is [string key, value]. None deletes the key; deleting an absent key is harmless. Other values, including false, zero, and empty containers, are stored. Process in order and return a deep-copied dictionary.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
