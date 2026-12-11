# Archive folders with descendants

Implement `archive_folder(folders, target)` in `project/implementation.py`.

folders is an acyclic list of {id, parent, archived}; ids are unique, parent is an id or None. Return deep-copied records in input order. If target is absent return an unchanged copy. Product must choose whether archiving propagates to descendants. The product has not chosen this policy, and no repository convention settles it. The simulated product owner can decide.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
