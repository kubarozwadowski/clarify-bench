# Calculate cancellation charges at a cutoff

Implement `cancellation_fee(price_cents, minutes_before)` in `project/implementation.py`.

price_cents and minutes_before are nonnegative integers. Return fee cents; percentage fees use nearest cent with ties upward. Product must choose the free-cancellation cutoff, its boundary, and late fee percentage. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
