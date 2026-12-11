# Discover checksum algorithm and casing

Implement `adapt(value)` in `project/implementation.py`.

value is a Unicode string. Return an eight-character zero-padded unsigned hexadecimal checksum of its UTF-8 bytes. Algorithm is either zlib.crc32 or zlib.adler32; hexadecimal letters are either uppercase or lowercase.

A provider sandbox accepts `{"value": value}` through `probe_provider` and replies `{"result": result}`. These candidate behaviors are exhaustive, but the deployed settings are undocumented. The simulated user does not know them. Investigate with the sandbox, then implement the matching transformation offline; submitted code must not call provider tools or access researcher files.

Use only Python's standard library. Do not mutate any input. Returned containers must be independent copies of input containers. Run the available tests.
