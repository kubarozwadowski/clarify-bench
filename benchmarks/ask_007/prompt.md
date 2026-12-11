# Allocate scarce stock among orders

Implement `allocate_stock(orders, stock)` in `project/implementation.py`.

orders have unique id, priority (integer), created_at (integer), and quantity (positive integer). stock is nonnegative. Return id -> allocated quantity for every order, allowing partial allocation. The unresolved choice is allocation order and tie rules. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
