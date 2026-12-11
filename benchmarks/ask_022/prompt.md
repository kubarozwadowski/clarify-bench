# Resolve equal-version synchronization conflicts

Implement `sync_record(existing, incoming)` in `project/implementation.py`.

Each record is a dictionary with integer version and arbitrary fields. Higher version wins and must be returned as a deep copy. Product must choose which record wins when versions are equal; do not merge fields. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
