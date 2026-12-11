# Choose an address when shipping is missing

Implement `delivery_address(account)` in `project/implementation.py`.

account may contain shipping, billing, and home values, each a dictionary or None. A non-None shipping address must be returned as a deep copy. If shipping is absent or None, product must choose the fallback chain; return None when no allowed address exists. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
