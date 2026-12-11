# Select whole records under a byte budget

Implement `pack_records(records, budget)` in `project/implementation.py`.

records is a list of Unicode strings and budget is a nonnegative integer. Return the longest leading sequence of WHOLE records whose UTF-8 bytes, plus one newline byte BETWEEN records, fit budget. Stop at the first record that would not fit; never skip it. Empty strings are records. Raise ValueError for negative budget.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
