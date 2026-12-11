# Normalize path components safely

Implement `normalize_path(path)` in `project/implementation.py`.

Input is a relative slash-separated path. Ignore empty components and dots. Resolve .. by removing the preceding component; raise ValueError if it would escape above the root. Reject paths starting with /. Backslash is an ordinary character. Return slash-joined components; empty result is the empty string.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
