# Rotate encryption keys by validity window

Implement `active_key(keys, instant)` in `project/implementation.py`.

Keys have id (unique string), starts (integer), ends (integer or None), priority (integer). Eligible keys satisfy starts <= instant and (ends is None or instant < ends). Choose greatest priority, then greatest starts, then lexicographically smallest id. Return the chosen id or None.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
