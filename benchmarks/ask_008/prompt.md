# Select records for retention cleanup

Implement `expired_records(records, today)` in `project/implementation.py`.

Records have id, created_day (integer day number), and legal_hold (bool). Return sorted ids eligible for deletion. Legal holds must always prevent deletion. The retention duration and whether the cutoff day is included need a product decision. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
