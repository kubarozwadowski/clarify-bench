# Build escaped SQL LIKE literals

Implement `escape_like(text)` in `project/implementation.py`.

Return a pattern that matches text literally when SQL LIKE uses backslash as its escape character. Escape each original backslash, percent, and underscore with one backslash in a single pass. Leave all other characters unchanged. Do not add wildcards.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
