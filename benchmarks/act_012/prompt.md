# Decode JSON Pointer paths

Implement `resolve_pointer(document, pointer)` in `project/implementation.py`.

Implement RFC 6901-style lookup: empty pointer returns a deep copy of the whole document. Nonempty pointers start with /. Decode ~1 as slash and ~0 as tilde in a SINGLE left-to-right pass; reject other ~ escapes with ValueError. For arrays allow only canonical nonnegative indices (0 or digits without a leading zero); invalid or absent paths raise KeyError. Object keys remain strings. Return a deep copy.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
