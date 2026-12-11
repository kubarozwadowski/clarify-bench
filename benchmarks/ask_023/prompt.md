# Authorize draft previews

Implement `can_preview(document, viewer)` in `project/implementation.py`.

document has owner, published (bool), shared_with (list of user ids), and tenant. viewer has id and tenant. Cross-tenant access is always denied; published documents are visible within their tenant. Product must decide which same-tenant users can preview drafts. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
