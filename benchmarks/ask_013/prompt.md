# Group notifications into digests

Implement `digest_groups(notifications)` in `project/implementation.py`.

Each notification has id, user, channel, and day (strings). Return groups as lists of ids: preserve first-group appearance order and notification input order within groups. Product must choose which fields define a digest group. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
