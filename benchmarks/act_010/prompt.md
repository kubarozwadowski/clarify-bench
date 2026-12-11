# Allocate integer cents proportionally

Implement `allocate_cents(total, weights)` in `project/implementation.py`.

total is a nonnegative integer. weights is a nonempty list of nonnegative integers with positive sum. Allocate by exact proportional shares: floor each share, then give remaining cents to descending fractional remainder, breaking ties by smaller input index. Return integer allocations summing to total. Reject invalid total or weights with ValueError.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
