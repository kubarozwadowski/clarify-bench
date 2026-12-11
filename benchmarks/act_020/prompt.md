# Coalesce adjacent equal state segments

Implement `coalesce_segments(segments)` in `project/implementation.py`.

Segments are [start,end,state] with integer start < end, in nonoverlapping chronological order. Merge only consecutive segments whose boundaries touch AND whose states compare equal. Preserve gaps. Return fresh deep-copied segments.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
