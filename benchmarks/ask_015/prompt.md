# Refund an order with shipping

Implement `refund_total(items_cents, shipping_cents, returned)` in `project/implementation.py`.

items_cents is a list of nonnegative item prices. returned contains distinct valid indices. shipping_cents is nonnegative. Return refund cents including returned item prices. Product must decide when, if ever, shipping is refunded. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
