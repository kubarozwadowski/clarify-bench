# Clip and merge availability

Implement `available_spans(spans, lower, upper)` in `project/implementation.py`.

lower <= upper. Treat all intervals as half-open integer spans. Clip spans to [lower, upper), remove empty intersections, sort and merge overlapping or touching spans. Return fresh lists. Raise ValueError if lower > upper or any input span has start > end.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
